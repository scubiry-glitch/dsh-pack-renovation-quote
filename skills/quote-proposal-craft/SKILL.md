---
name: quote-proposal-craft
description: 报价交付全流程：客户营销向方案报告+自检硬门（数字复算/SKU 来源/增项合法性）+机器人出单（引用 shared/quote-bot 纪律）。业务纪律底稿源自 rent-quote-skill（im/deliverables）。
---

# 报价交付全流程（quote-proposal-craft）

本技能属于装修报价领域包（renovation-quote）。技能 3，业务纪律底稿源自 `im/deliverables/rent-quote-skill/SKILL.md`（六章结构+自检清单，v0.2.0）与 `TOOL-GUIDE.md` §四~九（实战坑位）。

## 报告定位（v0.7 拍板）

**面向客户营销**：突出产品与套餐价值，语气友好；但营销语气不豁免任何硬门——总价/月付必须引用服务端 payment_breakdown，数字复算与三态纪律全量适用。成本与风险的内部决策口径如有需要另立版本，首版不做。

## 报告结构（references/quote-proposal-template.md）

结论先行（总价/月付）→ 产品与套餐价值说明 → 物料清单分表 → 付款方案对比（全款 vs 租金分期 vs 贷款，selected_rent_period 传 period_code，先查 options/payment）→ 服务承诺与流程 → 风险与待确认项 → 口径与假设。

## 自检硬门（发单前逐项过）

- [ ] **numbers-match**：逐条 totalPrice=quantity×unitPrice；totalAmount=小计之和；回读 GET quote/:id 与服务端一致（物料在 `data.categories`，不在 quotation_snapshot.categories）；
- [ ] **SKU 来源**：物料必须来自 materials 接口回执；产品过滤为 0 时按「分类聚合+编码前缀过滤+模糊 q 搜索」取数，无同名物料取最近似项并在 note 写明替换口径；数量估算标「量房后调」；
- [ ] **增项合法性**：extra_items 挂标准分类且 material_code 必须属当前城市/产品/版本（强校验）；**版本无此物料即不能报（v0.7 拍板）**——拆改服务未覆盖时进「待确认项」并在报告披露「该增项暂不可报」，不自造替代价；
- [ ] **参数全量显式传**：recalculate 不沿用付款参数；options 分页聚合 limit≤500；层级先对再动手（长名是版本不是产品）；
- [ ] **三态如实**：报错一次初始+两次有依据重试；422 类错误禁止重试创建；match-packages 空≠零价；options 可能混入测试脏数据，过滤后只用真实产品名；
- [ ] **口径与假设章**：手工推算仅在接口缺失时显式标注；限制与未做事项列全。

## 机器人出单

按 references/bot-conventions.md 与 `knowledge/shared/quote-bot/` 最新文档执行（系统指令+数据模型 Schema+API 调用说明；后端更新只换共享文件，包不发版）。出单后回读校验三项全过才算完成；定稿单不可改，DELETE 仅草稿，测试单用完即删。回归基准：单据 #7411（煦风全案毛坯V1/85.5㎡/3居/18期0首付/4增项/¥97,114.13）。

## 城市覆盖三层状态（v0.2.2 实证，成都轮）

开单前按顺序判定城市状态，三层各自处理：
1. **无在售版本**（options items 空）→ 占位，禁跨城借版本；
2. **有版本缺物料层**（category 分类数 0，如成都暮语/澄舍）→ 物料库未建，档位判断+占位；
3. **有物料缺匹配层**（`CONFIG_MISSING: missing_layers=["area_conversion_config"]`，如成都梵居/清舍）→ 出配置工单（样板照北京 XFQAMPV1 诊断结构：config_count/available_rooms/available_house_statuses/available_adapt_areas 40–260 逐平米），其余流程挂起。
成都配置工单：im-meizu/deliverables/报价机器人-成都版本配置工单-20261222.md；配置完成后按工单第四节验收路径跑通并复算资管主表。

## 出单演练教训（v0.2.1，2026-12-22，回执见 im-meizu/deliverables/出单演练回执_20261222）

- **开单前先查城市覆盖**：`options?city=<城>` 返回 items 为空即该城市无在售版本——本轮杭州为空，钱江世纪城标的只能出「结构+占位」，不得跨城市借用版本报价（版本绑定城市物料价）。
- **演练单生命周期**：generate-quote → GET 回读三项校验 → 归档回执 → DELETE 草稿（{id, deleted:true} 才算删净；GET 仍返回 draft 即未删）。回执归档目录与单据 id 一并记录。
- **套餐树自带折减/增补项**：物料树含「少做一个厨房/卫生间/卧室」折减项与「功能空间超平米」加价项——档位间价差可由 recalculate 面积/居室变化表达，不手工拼快照。
- **回归基准更新**：新增毛坯基准 #7428（煦风全案毛坯V1/90㎡/2居/全款/¥79,600）与老房基准 #7429（煦风全案老房V3/77㎡/2居/全款/¥97,900），两单回读一致后已删除，回执留档。

## 评审

writer 与 reviewer 不同会话（quote-designer 主笔、quote-auditor 独立评审）；评审逐区域出具 located evidence，复算承重数字，核 SKU 来源与增项合法性。
