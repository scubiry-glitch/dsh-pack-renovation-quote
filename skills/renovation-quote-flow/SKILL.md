---
name: renovation-quote-flow
description: 编排：访谈→资管测算→方案交付→出单→内容沉淀的调度与交接校验；只做调度不含业务逻辑。
---

# 装修报价全流程编排（renovation-quote-flow）

本技能属于装修报价领域包（renovation-quote）。技能 5（编排），对应场景 `renovation-quote-flow` 与团队模板 `renovation.team.quote-flow`。

## 任务图

| 任务 | 角色 | 依赖 | 产物 |
|---|---|---|---|
| t1 访谈整理 | renovation-advisor | — | interview-record.json |
| t2 资管测算 | asset-manager | t1 | 资管报告 + recommended_scheme（可 skipped） |
| t3 方案报告 | quote-designer | t1,t2 | 方案报告 + 自检记录 |
| t4 独立审核 | quote-auditor | t3 | located evidence 审核记录 |
| t5 机器人出单 | bot-operator | t4 | 报价单 + 回读校验 + PDF |
| t6 案例内容 | content-writer | t5 | 案例 PDF + 画像库更新 |

## 交接校验（references/pipeline-handoff.md）

- 每步产物清单齐全才放行下一步；t2 的 `recommended_scheme`（装不装/装什么档）必须作为 t3/t5 的显式输入；
- 报价交付后案例自动进入内容创作素材池（t6 素材池登记 draftEvidenceRef）；
- **降级路径**：无访谈记录/无资管测算 → 单独报价直通（t1 或 t2 标 skipped，执行记录标注原因），不影响 t3-t5 门禁强度。

## 编排纪律

- 编排只做调度与交接完整性校验，不含业务逻辑；业务判断归各技能；
- 供数与用数分离：ops-director 供行情/统计锚（provenance 负责），asset-manager/quote-designer 对判断负责；
- 全通道三态纪律：报错（一次初始+两次有依据重试，422 类禁止重试创建）/待补（缺口+影响写备注）/空序列（≠零价）；**编数字比不回答更严重**。
