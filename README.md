# 装修报价领域包（dsh-pack-renovation-quote）

v0.1.0 骨架。规划方案：`im/deliverables/装修报价领域包规划方案-v0.7.md`（v0.7 定稿，三个拍板问题已落定）。

## 包内容

- **专家 7 位**：renovation-advisor（访谈整理）/ asset-manager（资管测算）/ quote-designer（方案主笔）/ quote-auditor（独立审核+出单基准）/ content-writer（案例内容）/ bot-operator（机器人操作）/ ops-director（统计供数与口径把关）；
- **技能 5 个**：renovation-interview、asset-manager-craft、quote-proposal-craft、case-content-craft、renovation-quote-flow（编排）；
- **场景**：renovation-quote-flow（团队模板 renovation.team.quote-flow，六任务 DAG，含降级路径）；
- **输出模板 4 个**：方案报告（客户营销向）/ 资管测算 / 案例内容 / 访谈记录 JSON；
- **质量门禁**：renovation.quality——10 硬门（numbers-match、SKU 来源、参数全量显式传、三态如实、schema 完整、独立评审、provenance、案例可溯、n 值纪律、脱敏）+ 2 软门（营销语气、估算标注），maxRepairRounds=2；
- **references 七件套**：interview-record.schema.json、asset-manager-template.md、quote-proposal-template.md、bot-conventions.md、user-persona.schema.json、case-content-template.md、pipeline-handoff.md。

## 外部引用（不复制进包）

- 机器人接口契约：`knowledge/shared/quote-bot/`（后端更新只换共享文件，包不发版）；
- 数据通道（v0.1.1）：zhijian MCP 优先（`https://zhijianmcp.ke.com/mcp`，凭据读本机 `im/credentials.zhijian-mcp.local.json`，token 不入包；商圈级租赁 `zyt_rent_bizcircle_room_area` 挂牌/成交分列，城市级 `zyt_market_index`/`zyt_rent_index_ratio`）→ expert_provider_call（realestate.*）→ 贝壳 CLI 仅应急（用前 `beike doctor`）；
- 工艺基准：zhijian-rent-pricing（资管测算）、zhijian-report-craft（门禁参照）——只读引用。

## 待办（v0.2.0 前）

1. 用真实单据 #7411 做回归验收（generate-quote+recalculate 同参数比对 ¥97,114.13）；
2. 龙港新村 502 PDF 样板复制进包（现引用会话入站目录，可能被清理）；
3. 历史访谈记录与 #7334/#7409 案例库种子导入；
4. 本地 `scripts/gen-pack.py` 为生成脚本，重新生成后须重算各 skill.json 的 source.digest。
