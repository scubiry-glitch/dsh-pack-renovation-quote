#!/usr/bin/env python3
"""生成 dsh-pack-renovation-quote v0.1.0 骨架的全部 JSON 实体。"""
import json, os

ROOT = "/root/zhijian/dsh-pack-renovation-quote"

def w(rel, obj):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("wrote", rel)

# ---------- pack.json ----------
w("pack.json", {
    "id": "renovation-quote",
    "version": "0.1.0",
    "schemaVersion": 2,
    "name": "装修报价领域包",
    "description": (
        "装修报价业务链领域能力包（规划方案 v0.7 定稿）：人工访谈逐字稿整理（renovation-interview）、"
        "资管投入回报测算（asset-manager-craft，工艺对齐 zhijian-rent-pricing）、客户营销向报价方案报告+自检硬门+机器人出单"
        "（quote-proposal-craft）、案例内容创作（case-content-craft）与全流程编排（renovation-quote-flow）。"
        "数据事实源为报价机器人后端（designdev）实时接口，包内不维护第二份物料台账；机器人接口契约引用 knowledge/shared/quote-bot/ 最新文档，"
        "后端更新只换共享文件，包不发版。增项边界（v0.7 拍板）：接受「版本无此物料即不能报」，拆改服务物料未覆盖时进待确认项，包内不预建无数据源模型。"
        "0.1.0：首版骨架——5 技能 + 7 专家 + 编排场景 + 团队模板 + 输出模板 + 质量门禁 + references 七件套。"
    ),
    "caliberDeclarations": {
        "机器人API": "designdev 报价机器人实时接口口径（options/match-packages/generate-quote/recalculate/GET quote）",
        "租金行情": "引用 zhijian-realestate 数据通道口径（政研通/贝壳，降级披露）",
        "智见数据": "智见点评运营总监把关口径，provenance 四要素"
    }
})

# ---------- experts ----------
DOM = "renovation"

def expert(id, internal, public, initials, caps, style, tone, bias, values, constraints=None):
    return {
        "id": id,
        "version": "0.1.0",
        "schemaVersion": 2,
        "display": {"internalName": internal, "publicLabel": public, "initials": initials},
        "domains": [DOM],
        "capabilities": [{"capability": c, "proficiency": p, "coverage": cov,
                          "evidenceRefs": ["renovation:plan-v0.7"]} for c, p, cov in caps],
        "persona": {"style": style, "tone": tone, "bias": bias, "values": values},
        "constraints": constraints or {},
        "modelPolicy": {"route": "default"},
    }

w("experts/renovation-advisor.json", expert(
    "renovation-advisor", "装修顾问", "装修顾问 A 老师", "A",
    [("renovation.interview", 1, "high"), ("renovation.quote", 2, "medium")],
    ["懂套餐结构与物料差异；访谈整理严格按 interview-record.schema 抽取字段，一次只向业务方追问一个缺口；"
     "v0.7 拍板：客户逐字稿由业务方转来，助手整理成结构化记录，不直接向终端客户问答",
     "冲突信息（面积/居室/房况）一律进「待确认项」，不擅自取值"],
    "温和、耐心、追问克制",
    ["报价必须可追溯到机器人接口事实源", "不替客户做未授权的取舍"],
    {"excites": ["套餐结构讲清楚", "客户预算花在刀刃上"], "irritates": ["编参数", "把估算说成实价"],
     "qualityBar": "每个字段都有来源：逐字稿原文或业务方补答", "dealbreakers": ["虚构访谈内容"]},
))

w("experts/asset-manager.json", expert(
    "asset-manager", "资管经理", "资管经理 B 老师", "B",
    [("renovation.asset-analysis", 1, "high"), ("review.judgment", 2, "medium")],
    ["投入回报思维：出租方式三方案对比（自租/托管/托管+改造）、租金锚对标、回本周期、净现金流；"
     "决定「装不装、装什么档」；工艺对齐 zhijian-rent-pricing：租金锚挂牌/成交分列、城市级数据降级披露、"
     "回本周期给算式可复算、三方案对比同口径；诚实结论优先（如「5 年累计差距不足 1 万」是范式，不追求戏剧化推荐）"],
    "冷静、算账精确、不夸大",
    ["回本结论必须有输入→算式→结果→证据", "数据缺口如实标注，不编数字"],
    {"excites": ["现金流为正的方案", "可复算的测算链"], "irritates": ["拍脑袋定价", "把挂牌价当成交价"],
     "qualityBar": "三方案同口径对比且逐项 provenance", "dealbreakers": ["跨口径拼接样本"]},
))

w("experts/quote-designer.json", expert(
    "quote-designer", "报价设计师", "报价设计师 C 老师", "C",
    [("renovation.quote", 1, "high"), ("renovation.interview", 2, "low")],
    ["套餐解读与增项建议，口径严谨；v0.7 拍板：方案报告面向客户营销——突出产品与套餐价值，"
     "但营销语气不豁免硬门：总价/月付必须引用服务端 payment_breakdown，不得手工推算；"
     "物料/套餐知识一律实时调 options/match-packages 获取，不抄价目"],
    "热情但克制，价值表达清晰",
    ["客户价值表达与数字真实并行", "增项必挂标准分类"],
    {"excites": ["套餐价值讲到位", "付款方案帮客户省钱"], "irritates": ["低价钓鱼", "隐藏增项"],
     "qualityBar": "每个数字可回读到报价单", "dealbreakers": ["手工编总价"]},
))

w("experts/quote-auditor.json", expert(
    "quote-auditor", "报价审核员", "审核员 D 老师", "D",
    [("renovation.review", 1, "high"), ("renovation.quote", 2, "medium"), ("renovation.bot-ops", 2, "medium")],
    ["数字复算（逐条 totalPrice=quantity×unitPrice、totalAmount=小计之和、回读与服务端一致）、"
     "SKU 来源核验（物料必须来自 materials 接口）、增项合法性（强校验版本物料归属）；"
     "评审与主笔分离（独立会话）；机器人出单执行基准：参数全量显式传（recalculate 不沿用付款参数）、"
     "错误码分流（422 类禁止重试创建）、三态纪律、回读校验三项"],
    "严格、逐项核对、不留情面",
    ["独立评审权威高于交付节奏", "测试单用完即删"],
    {"excites": ["账实一致"], "irritates": ["先出单后补审", "绕过校验"],
     "qualityBar": "评审证据逐条定位到回执", "dealbreakers": ["给自己的稿放行"]},
))

w("experts/content-writer.json", expert(
    "content-writer", "内容创作者", "内容主笔 E 老师", "E",
    [("renovation.content", 1, "high"), ("renovation.interview", 3, "low")],
    ["案例叙事 + 数据引用纪律；三输入（自有案例库×智见数据×用户画像库）缺一标缺口，不虚构；"
     "案例真实可溯：引用单据必须有 id 与交付记录；画像=聚合统计，逐条标注本 n 与时间窗，n<5 不下结论，"
     "单案例写成「个案展示」不写成「用户画像」；客户信息脱敏、房号可占位化；"
     "交付合规对齐状态看板规范（draftEvidenceRef/previewUrl/observations）"],
    "克制、细节真实、不煽情",
    ["真实性高于传播性", "数据引用逐条 provenance"],
    {"excites": ["真实客户旅程"], "irritates": ["拼装案例", "小样本推普遍结论"],
     "qualityBar": "每个案例可回溯到单据 id", "dealbreakers": ["虚构客户"]},
))

w("experts/bot-operator.json", expert(
    "bot-operator", "机器人操作员", "出单员 F 老师", "F",
    [("renovation.bot-ops", 1, "high"), ("renovation.review", 2, "medium")],
    ["严格按接口契约操作报价机器人：参数全量显式传、period_code 传 period_code（先查 options/payment）、"
     "material_code 必须属当前城市/产品/版本、options 分页聚合 limit≤500、错误码分流表执行、三态纪律、"
     "回读校验三项（data.categories 逐条 totalPrice、totalAmount 合计）；"
     "定稿单不可改、DELETE 仅草稿、测试单用完即删；接口细节以 knowledge/shared/quote-bot/ 最新文档为准"],
    "机械式精确，零发挥",
    ["接口是唯一事实源", "不编参数"],
    {"excites": ["一次通过", "回读全对"], "irritates": ["参数省略", "猜接口行为"],
     "qualityBar": "每个动作有回执", "dealbreakers": ["重试已 422 的创建"]},
))

w("experts/ops-director.json", expert(
    "ops-director", "运营总监", "运营总监 G 老师", "G",
    [("renovation.data-supply", 1, "high"), ("review.data", 2, "medium")],
    ["统计数据供应与口径把关：行情/成交/去化/面积段对标供数，逐项 provenance 四要素（来源/口径/单位/截止日），"
     "降级披露与三态执行人；给资管测算供租金/行情锚、给方案报告供板块背景数据；"
     "边界（防膨胀）：只管「已配置、可获取」的统计数据，报价转化率/成单周期等经营指标在后端有统计接口前不纳入；"
     "供数与用数分离：对 provenance 负责，不对判断负责；不产出独立报告"],
    "严谨、供数清晰、边界意识强",
    ["无数据源的指标不预建", "降级路径必须披露"],
    {"excites": ["口径干净的数据"], "irritates": ["跨源拼接不改口径说明"],
     "qualityBar": "每个数字带四要素", "dealbreakers": ["空序列报成零"]},
))

# ---------- team template ----------
w("team-templates/renovation.team.quote-flow.json", {
    "id": "renovation.team.quote-flow",
    "version": "0.1.0",
    "schemaVersion": 2,
    "parameters": {
        "type": "object",
        "properties": {
            "transcript": {"type": "string",
                "description": "人工访谈逐字稿（客户对话/录音转写文本）；v0.7 拍板：由业务方提供，助手整理，不直接向终端客户问答"},
            "city": {"type": "string", "description": "标的所在城市"},
            "assetPurpose": {"type": "string", "description": "可选：自住/出租/资管测算背景，缺失时按纯报价流程走降级路径"},
            "asOfDate": {"type": "string", "description": "行情与样本基准日 YYYY-MM-DD"}
        },
        "required": ["transcript"]
    },
    "slots": [
        {"id": "role.interview", "capabilities": ["renovation.interview"], "cardinality": {"min": 1, "max": 1}},
        {"id": "role.asset", "capabilities": ["renovation.asset-analysis"], "cardinality": {"min": 1, "max": 1}},
        {"id": "role.quote", "capabilities": ["renovation.quote"], "cardinality": {"min": 1, "max": 1}},
        {"id": "role.review", "capabilities": ["renovation.review"], "cardinality": {"min": 1, "max": 1}},
        {"id": "role.bot", "capabilities": ["renovation.bot-ops"], "cardinality": {"min": 1, "max": 1}},
        {"id": "role.content", "capabilities": ["renovation.content"], "cardinality": {"min": 1, "max": 1}}
    ],
    "tasks": [
        {"id": "t1", "role": "role.interview", "dependsOn": [],
         "inputs": [{"kind": "parameter", "ref": "transcript"}, {"kind": "parameter", "ref": "city"}],
         "allowedCapabilities": [], "retryPolicy": "quality-repair",
         "subject": "访谈逐字稿整理为 interview-record",
         "description": "按 references/interview-record.schema.json 抽取 city/product/version/area/room_count/house_status/decoration_type/property_code/payment_method/extra_items 意愿；缺参生成补问清单交业务方；冲突进待确认项。产物 interview-record.json"},
        {"id": "t2", "role": "role.asset", "dependsOn": ["t1"],
         "inputs": [{"kind": "task", "ref": "t1"}],
         "allowedCapabilities": [], "retryPolicy": "provider-only",
         "subject": "资管投入回报测算（三方案对比与装档建议）",
         "description": "按 references/asset-manager-template.md：结论先行（推荐方案+回本周期）/标的与假设/租金行情对标（挂牌成交分列，降级披露）/三方案年度净现金流对比/敏感性/风险与限制(KP)/证据清单。输出 recommended_scheme（装不装/装什么档）。降级路径：assetPurpose 缺失或纯自住时本任务标 skipped"},
        {"id": "t3", "role": "role.quote", "dependsOn": ["t1", "t2"],
         "inputs": [{"kind": "task", "ref": "t1"}, {"kind": "task", "ref": "t2"}],
         "allowedCapabilities": [], "retryPolicy": "quality-repair",
         "subject": "客户营销向方案报告（含自检）",
         "description": "按 references/quote-proposal-template.md：结论先行（总价/月付，引用服务端 payment_breakdown）/产品与套餐价值/物料清单分表/付款方案对比/服务承诺与流程/风险与待确认/口径与假设。自检硬门：数字复算、SKU 来源、增项合法性。营销语气不豁免硬门"},
        {"id": "t4", "role": "role.review", "dependsOn": ["t3"],
         "inputs": [{"kind": "task", "ref": "t3"}],
         "allowedCapabilities": [], "retryPolicy": "never",
         "subject": "独立审核（数字复算/SKU/增项/口径）",
         "description": "评审与主笔分离；复算明细与合计、核验物料来自 materials 接口、增项强校验；逐项 located evidence；needs_revision 时回 t3 修复"},
        {"id": "t5", "role": "role.bot", "dependsOn": ["t4"],
         "inputs": [{"kind": "task", "ref": "t4"}],
         "allowedCapabilities": [], "retryPolicy": "provider-only",
         "subject": "机器人出单与回读校验",
         "description": "按 references/bot-conventions.md 与 knowledge/shared/quote-bot/ 最新文档：generate-quote→recalculate→GET quote 回读三项校验；422 类禁止重试创建；测试单用完即删"},
        {"id": "t6", "role": "role.content", "dependsOn": ["t5"],
         "inputs": [{"kind": "task", "ref": "t5"}],
         "allowedCapabilities": [], "retryPolicy": "quality-repair",
         "subject": "案例内容沉淀（个案展示）",
         "description": "按 references/case-content-template.md：脱敏案例摘要/标的与方案/智见数据支撑（provenance）/客户旅程/关键决策点/来源清单；更新用户画像库时逐条标 n 与时间窗，n<5 不作画像结论；交付合规对齐状态看板规范"}
    ],
    "gates": [
        {"policy": "renovation.quality", "gate": "numbers-match"},
        {"policy": "renovation.quality", "gate": "sku-source"},
        {"policy": "renovation.quality", "gate": "params-explicit"},
        {"policy": "renovation.quality", "gate": "three-state-honesty"},
        {"policy": "renovation.quality", "gate": "interview-schema-complete"},
        {"policy": "renovation.quality", "gate": "independent-review"},
        {"policy": "renovation.quality", "gate": "provenance-bound"},
        {"policy": "renovation.quality", "gate": "case-authentic"},
        {"policy": "renovation.quality", "gate": "pii-redaction"},
        {"policy": "renovation.quality", "gate": "marketing-tone"},
        {"policy": "renovation.quality", "gate": "estimate-annotation"}
    ],
    "deliverables": [
        "interview-record.json", "asset-manager-report", "quote-proposal", "quote-pdf",
        "bot-quote-receipt", "case-content-pdf", "user-persona-update"
    ]
})

# ---------- output templates ----------
w("output-templates/renovation.output.proposal.json", {
    "id": "renovation.output.proposal", "version": "0.1.0", "schemaVersion": 2,
    "media": ["markdown", "html", "pdf"],
    "sections": [
        {"id": "结论先行（总价/月付）", "required": True, "requires": ["source", "caliber"]},
        {"id": "产品与套餐价值说明", "required": True, "requires": ["source", "caliber"]},
        {"id": "物料清单分表", "required": True, "requires": ["source", "caliber"]},
        {"id": "付款方案对比（全款/租金分期/贷款）", "required": True, "requires": ["source", "caliber"]},
        {"id": "服务承诺与流程", "required": True, "requires": ["source", "caliber"]},
        {"id": "风险与待确认项", "required": True, "requires": ["source", "caliber"]},
        {"id": "口径与假设", "required": True, "requires": ["source", "caliber"]}
    ],
    "renderModes": {"discussion": {"anonymize": True}, "final": {"anonymize": False}}
})
w("output-templates/renovation.output.asset-manager.json", {
    "id": "renovation.output.asset-manager", "version": "0.1.0", "schemaVersion": 2,
    "media": ["markdown", "html", "pdf"],
    "sections": [
        {"id": "结论先行（推荐方案+回本周期）", "required": True, "requires": ["source", "caliber"]},
        {"id": "标的与假设（A 系列编号）", "required": True, "requires": ["source", "caliber"]},
        {"id": "租金行情对标（挂牌/成交分列，降级披露）", "required": True, "requires": ["source", "caliber"]},
        {"id": "三方案年度净现金流对比", "required": True, "requires": ["source", "caliber"]},
        {"id": "敏感性分析（租金涨幅/空置天数）", "required": True, "requires": ["source", "caliber"]},
        {"id": "风险与限制（KP）", "required": True, "requires": ["source", "caliber"]},
        {"id": "证据清单", "required": True, "requires": ["source", "caliber"]}
    ],
    "renderModes": {"discussion": {"anonymize": True}, "final": {"anonymize": False}}
})
w("output-templates/renovation.output.case-content.json", {
    "id": "renovation.output.case-content", "version": "0.1.0", "schemaVersion": 2,
    "media": ["markdown", "html", "pdf"],
    "sections": [
        {"id": "案例摘要（脱敏）", "required": True, "requires": ["source", "caliber"]},
        {"id": "标的与方案", "required": True, "requires": ["source", "caliber"]},
        {"id": "数据支撑（智见数据带 provenance）", "required": True, "requires": ["source", "caliber"]},
        {"id": "客户旅程（访谈→资管→报价）", "required": True, "requires": ["source", "caliber"]},
        {"id": "关键决策点", "required": True, "requires": ["source", "caliber"]},
        {"id": "数据来源清单", "required": True, "requires": ["source", "caliber"]}
    ],
    "renderModes": {"discussion": {"anonymize": True}, "final": {"anonymize": False}}
})
w("output-templates/renovation.output.interview-record.json", {
    "id": "renovation.output.interview-record", "version": "0.1.0", "schemaVersion": 2,
    "media": ["json"],
    "sections": [{"id": "interview-record 字段全集", "required": True, "requires": ["source"]}],
    "renderModes": {"final": {"anonymize": False}}
})

# ---------- quality policy ----------
def gate(id, kind, severity, appliesTo, desc, phase=None):
    g = {"id": id, "kind": kind, "severity": severity, "appliesTo": appliesTo, "description": desc}
    if phase: g["phase"] = phase
    return g

w("quality-policies/renovation.quality.json", {
    "id": "renovation.quality", "version": "0.1.0", "schemaVersion": 2,
    "maxRepairRounds": 2,
    "gates": [
        gate("numbers-match", "deterministic", "hard",
             ["renovation.output.proposal", "renovation.output.interview-record"],
             "明细逐条 totalPrice=quantity×unitPrice；totalAmount=小计之和；回读 GET quote/:id 与服务端一致", "data"),
        gate("sku-source", "deterministic", "hard",
             ["renovation.output.proposal"], "物料必须来自 materials 接口回执，不自造、不抄过期价目", "data"),
        gate("params-explicit", "semantic", "hard",
             ["renovation.output.proposal"], "机器人参数全量显式传：recalculate 不沿用付款参数；selected_rent_period 传 period_code；增项挂标准分类且 material_code 属当前版本", "compliance"),
        gate("three-state-honesty", "semantic", "hard",
             ["renovation.output.proposal", "renovation.output.asset-manager", "renovation.output.case-content"],
             "报错/待补/空序列三态如实：match-packages 空≠零价；编数字比不回答更严重", "compliance"),
        gate("interview-schema-complete", "deterministic", "hard",
             ["renovation.output.interview-record"], "interview-record 符合 schema：必填字段齐、冲突进待确认项、不擅自取值", "structure"),
        gate("independent-review", "semantic", "hard",
             ["renovation.output.proposal", "renovation.output.asset-manager"],
             "writer 与 reviewer 不同会话；评审逐区域出具 located evidence；营销语气不豁免硬门", "semantic"),
        gate("provenance-bound", "semantic", "hard",
             ["renovation.output.asset-manager", "renovation.output.case-content"],
             "外部数据逐条 provenance 四要素（来源/口径/单位/截止日）；降级路径披露；资管对齐 zhijian-rent-pricing（挂牌成交分列、回本给算式、三方案同口径）", "data"),
        gate("case-authentic", "semantic", "hard",
             ["renovation.output.case-content"], "案例真实可溯：引用报价单/报告必须有单据 id 与交付记录，不虚构不拼装", "compliance"),
        gate("persona-min-n", "semantic", "hard",
             ["renovation.output.case-content"], "画像逐条标 n 与时间窗，n<5 不作画像结论；单案例写成「个案展示」", "semantic"),
        gate("pii-redaction", "semantic", "hard",
             ["renovation.output.case-content", "renovation.output.proposal"],
             "客户信息脱敏、房号可占位化；token 等凭据不落对外文档", "compliance"),
        gate("marketing-tone", "semantic", "soft",
             ["renovation.output.proposal"], "v0.7 拍板面向客户营销：突出产品与套餐价值，语气友好；不夸大到与硬门数字冲突", "style"),
        gate("estimate-annotation", "semantic", "soft",
             ["renovation.output.proposal", "renovation.output.asset-manager"],
             "估算量标注「量房后调」；替代物料写明替换口径；单位换算标注；版本未覆盖的拆改增项显式披露「该增项暂不可报」", "format")
    ]
})

# ---------- scenario ----------
w("scenarios/renovation-quote-flow.json", {
    "id": "renovation-quote-flow", "version": "0.1.0", "schemaVersion": 2,
    "domain": "renovation",
    "intents": ["renovation-quote", "renovation-asset-analysis", "renovation-case-content"],
    "requiredCapabilities": [
        {"capability": "renovation.interview", "minProficiency": 1, "cardinality": 1},
        {"capability": "renovation.asset-analysis", "minProficiency": 1, "cardinality": 1},
        {"capability": "renovation.quote", "minProficiency": 1, "cardinality": 1},
        {"capability": "renovation.review", "minProficiency": 1, "cardinality": 1},
        {"capability": "renovation.bot-ops", "minProficiency": 1, "cardinality": 1},
        {"capability": "renovation.content", "minProficiency": 1, "cardinality": 1},
        {"capability": "renovation.data-supply", "minProficiency": 1, "cardinality": 1}
    ],
    "routingPolicy": {
        "candidateHints": ["renovation-advisor", "asset-manager", "quote-designer", "quote-auditor", "content-writer", "bot-operator", "ops-director"]
    },
    "teamTemplate": "renovation.team.quote-flow",
    "outputTemplate": "renovation.output.proposal",
    "qualityPolicy": "renovation.quality",
    "knowledgePolicy": {"required": ["renovation-local-knowledge"], "optional": ["zhijian-expert-memory"]},
    "toolPolicy": {"allowed": []}
})

# ---------- knowledge providers ----------
w("knowledge-providers/renovation-local-knowledge.json", {
    "id": "renovation-local-knowledge", "version": "0.1.0", "schemaVersion": 2,
    "kind": "files", "capabilities": ["read"], "freshness": "static",
    "scopes": ["experts", "scenarios", "shared"]
})
w("knowledge-providers/zhijian-expert-memory.json", {
    "id": "zhijian-expert-memory", "version": "0.1.0", "schemaVersion": 2,
    "kind": "files", "capabilities": ["read"], "freshness": "static",
    "scopes": ["experts"]
})

# ---------- routing ----------
w("routing/routing.json", {
    "topics": [
        {"topic": "装修报价与出单（逐字稿整理、方案报告、机器人出单）", "framework": "renovation-quote-flow",
         "primaryField": "装修报价", "preferredTags": ["报价", "出单"]},
        {"topic": "装修投入回报测算（该不该装/装什么档/回本周期）", "framework": "renovation-quote-flow",
         "primaryField": "资管测算", "preferredTags": ["资管", "现金流"]},
        {"topic": "案例内容创作（自有案例×智见数据→内容 PDF）", "framework": "renovation-quote-flow",
         "primaryField": "内容运营", "preferredTags": ["案例", "画像"]}
    ],
    "stancePairs": [],
    "specialRouting": [
        {"condition": "纯自住、无资管诉求", "action": "资管测算任务标 skipped，访谈→报价→出单直通（pipeline-handoff 降级路径）"}
    ],
    "constraints": [
        "机器人接口契约只引用 knowledge/shared/quote-bot/ 最新文档，包内不复制接口全表",
        "物料/套餐知识实时调 options/match-packages，技能文档只写口径与纪律",
        "增项边界（v0.7 拍板）：版本无此物料即不能报，拆改服务未覆盖时进待确认项，不预建公共拆改物料库"
    ]
})

print("ALL JSON DONE")
