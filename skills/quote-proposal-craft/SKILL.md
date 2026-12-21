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

## 评审

writer 与 reviewer 不同会话（quote-designer 主笔、quote-auditor 独立评审）；评审逐区域出具 located evidence，复算承重数字，核 SKU 来源与增项合法性。
