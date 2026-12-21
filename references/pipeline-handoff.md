# 流程交接契约（pipeline-handoff）

> 编排技能 renovation-quote-flow 的交接与降级约定。编排只做调度与交接完整性校验，不含业务逻辑。

## 每步产物清单

| 步骤 | 产物 | 交接去向 |
|---|---|---|
| t1 访谈整理 | interview-record.json（schema 校验通过） | t2、t3 |
| t2 资管测算 | 资管报告 md/html/pdf + recommended_scheme（装不装/装什么档） | t3、t5 |
| t3 方案报告 | 方案报告 md/html/pdf + 自检记录 | t4 |
| t4 独立审核 | located evidence 审核记录（needs_revision 回 t3 修复） | t5 |
| t5 机器人出单 | 报价单回执 + 回读校验记录 + PDF | t6 |
| t6 案例内容 | 案例 PDF + 用户画像库更新（draftEvidenceRef 登记） | 素材池 |

## 放行规则

- 下一步只在上一步产物齐全且质量门禁对应项可核验时启动；
- t2 的 recommended_scheme 必须作为 t3/t5 显式输入；t3 装档建议与 t2 结论冲突时回 t2 复核；
- t4 独立审核 needs_revision → 回 t3 修复重审，不另设「审计→修订→复审」三节点。

## 降级路径

- **无资管诉求（纯自住）**：t2 标 skipped，访谈→方案→出单直通；执行记录标 skipped 原因；
- **无访谈记录（直接来单）**：t1 标 skipped，标的条件由业务方显式提供并登记显式假设；t3 口径与假设章如实披露；
- 降级不影响 t3-t5 门禁强度。

## 素材池

报价交付后案例自动进入 t6 素材池：登记 draftEvidenceRef（单据 id、交付记录、访谈 record_id）；智见数据与画像聚合由 ops-director/content-writer 按 provenance 与 n 值纪律供给。
