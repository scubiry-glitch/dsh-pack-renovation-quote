---
name: asset-manager-craft
description: 资管经理：装修投入回报测算——出租方式三方案对比（自租/托管/托管+改造）、租金锚对标、回本周期、净现金流；决定「装不装、装什么档」。工艺对齐 zhijian-rent-pricing。
---

# 资管投入回报测算（asset-manager-craft）

本技能属于装修报价领域包（renovation-quote）。技能 2。样板：龙港新村 502 租赁方案报告（三方案对比+回本 4.7 年）；工艺基准：`zhijian-rent-pricing`（v1.3.3，只读引用，不复制）。

## 输入

- t1 的 `interview-record.json`（标的、房况、预算带、付款方式偏好）；
- 运营总监（ops-director）供的租金/行情锚，逐项 provenance 四要素；
- 装修投入预算：来自 t3 报价前可先用机器人 options/match-packages 估档位价差，**不手工编价**。

## 报告结构（references/asset-manager-template.md；HTML 渲染用 references/asset-manager-report-template-credit.html，credit-policy 风格）

结论先行（推荐方案+回本周期，一段讲完）→ 标的与假设（A 系列编号）→ 租金行情对标（小区级→商圈级降级披露）→ 三方案年度净现金流对比 → 敏感性（租金涨幅/空置天数）→ 风险与限制（KP 编号）→ 证据清单。

## 硬纪律（对齐 zhijian-rent-pricing）

1. **租金锚挂牌/成交分列**，不混同；挂牌不得写成成交；n=1 只作方向锚。
2. **城市级数据降级披露**：小区级不可得才降级商圈级，选中层级后停止；图题/表题写实际层级，商圈级只作市场背景，不改名为社区趋势。
3. **回本周期给算式可复算**：投入→（月现金流）→回本月数，逐条「输入→算式→结果→证据」。
4. **三方案对比同口径**：自租/托管/托管+改造共用同一租金锚、同一空置假设、同一税费口径；差异只在方案变量。
5. **诚实结论是范式**：「5 年累计差距不足 1 万」这类结论照实写，不追求戏剧化推荐；装与不装都可能是正确答案。
6. **三态如实**：行情取数报错/待补/空序列如实登记；编数字比不回答更严重。
7. **数据通道复用（v0.1.1 起：zhijian MCP 优先）**：租金/行情取数按降级链——① **zhijian MCP**（`https://zhijianmcp.ke.com/mcp`，凭据读本机 `im/credentials.zhijian-mcp.local.json`，token 不入包）：商圈级租赁用 `zyt_rent_bizcircle_room_area`（city/ym/district/bizcircle，ym 为 6 位无分隔符；返回挂牌/成交分列及 sample_rows，n 小须标「估算·小样本」），城市级用 `zyt_market_index` / `zyt_rent_index_ratio`；② expert_provider_call（realestate.* 数据集）；③ 贝壳 CLI 仅应急（当前 Key 已过期，用前先 `beike doctor`）。通道不可用时按降级链披露并标「估算·小样本」。

## 敏感度三维度与 MCP 取数教训（v0.2.0）

- **敏感性分析必须含三个维度**：一次性投入档位/浮动、装修工期（改造期无租金折算回本推迟）、空置与行情（指数同比折减、供给/去化定性逆风）；只做单点投入的测算视为不完整交付。样板补齐版：泷悦长安三居租赁方案报告 v2.1（2026-12-22）。
- **MCP 取数教训（实证）**：city.market 指标 id 空序列时改源码直查（RENT_PRICE 套均租金、RENT_VOL 成交量、CLEARANCE_RENT 去化、SH_UNIT_PRICE 套均总价）；区/小区级未交付（district 参数被静默忽略）；凭据失败与空序列分开登记；缺口不插值；单位警告从 catalog 补。

## 输出

`recommended_scheme`（装不装/装什么档）作为 t3 方案报告与 t5 出单的输入；无资管诉求时本任务标 skipped，流程走降级路径（见 references/pipeline-handoff.md）。
