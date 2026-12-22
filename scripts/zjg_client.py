#!/usr/bin/env python3
"""智见 MCP 复用客户端（装修报价领域包 v0.2.1）
教训落包：SSE+会话协议 / WAF 需 UA/Origin / 超时 >=120s / 空返回先换 pt 分区。
用法：
  from zjg_client import Zjg
  z = Zjg()                       # 凭据读 ../../im/credentials.zhijian-mcp.local.json（token 不入包不入日志）
  z.call("zjg_list", {})
  z.fetch_wide(city="北京市", geo_level="BIZCIRCLE", stat_month="202611")  # 自动探测最近有数 pt；apiKey 从环境 ZJG_API_KEY 或凭据文件读取
"""
import json, os, urllib.request, datetime

CRED_CANDIDATES = [
    os.path.join(os.path.dirname(__file__), "../../im/credentials.zhijian-mcp.local.json"),
    os.path.expanduser("/root/zhijian/zhijianharness-main/im/credentials.zhijian-mcp.local.json"),
]

class Zjg:
    def __init__(self, timeout=150):
        cred = None
        for p in CRED_CANDIDATES:
            if os.path.exists(p):
                cred = json.load(open(p)); break
        if not cred:
            raise FileNotFoundError("zhijian MCP 凭据未找到（token 不入包）")
        self.base = cred["base_url"]; self.tok = cred["auth"]["token"]; self.timeout = timeout
        self.cred = cred
        # WAF 教训：Origin/Referer 必须是站点根（带路径会被 403）
        self.origin = "/".join(self.base.split("/")[:3])
        self.sid = None
        self._init()

    def _post(self, payload):
        h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
             "Authorization": f"Bearer {self.tok}", "User-Agent": "Mozilla/5.0 (zhijian-mcp-client)",
             "Origin": self.origin, "Referer": self.origin}
        if self.sid: h["Mcp-Session-Id"] = self.sid
        req = urllib.request.Request(self.base, data=json.dumps(payload).encode(), headers=h)
        r = urllib.request.urlopen(req, timeout=self.timeout)
        self.sid = self.sid or r.headers.get("Mcp-Session-Id")
        raw = r.read().decode().strip()
        if not raw: return None          # notifications 等空响应（202）合法
        for line in raw.splitlines():
            if line.startswith("data:"):
                d = line[5:].strip()
                if d: return json.loads(d)
        return json.loads(raw)

    def _init(self):
        self._post({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                    "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                               "clientInfo": {"name": "renovation-quote-pack", "version": "0.2.1"}}})
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def call(self, name, args):
        m = self._post({"jsonrpc": "2.0", "id": 9, "method": "tools/call",
                        "params": {"name": name, "arguments": args}})
        t = m["result"]["content"][0]["text"]
        try: return json.loads(t)
        except Exception: return t

    def fetch_wide(self, city, geo_level="BIZCIRCLE", slice_kind="TOTAL", stat_month="202611",
                   api_key=None, probe_days=5):
        """重点50城抽样月度宽表；教训2：pt 分区先探测，空返回自动回退 probe_days 天。
        apiKey 不入包：默认从环境变量 ZJG_API_KEY 或凭据文件 credentials.zhijian-mcp.local.json 读取。"""
        if api_key is None:
            api_key = os.environ.get("ZJG_API_KEY")
            if not api_key:
                cred = self._credentials()
                api_key = self.cred["auth"]["token"]
        for back in range(probe_days):
            pt = (datetime.date.today() - datetime.timedelta(days=2 + back)).isoformat()
            r = self.call("zjg_fetch", {"apiKey": api_key, "params": {
                "pt": pt, "cityName": city, "geoLevel": geo_level,
                "sliceKind": slice_kind, "statMonth": stat_month}})
            if r.get("returned"):
                r["_pt_used"] = pt
                return r
        r["_probe_exhausted"] = True
        return r

if __name__ == "__main__":
    z = Zjg()
    r = z.fetch_wide("北京市")
    print("returned:", r.get("returned"), "pt:", r.get("_pt_used"))
