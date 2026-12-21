# 报价方案报告模板（quote-proposal-template）

> v0.7 拍板：面向客户营销；营销语气不豁免硬门。纪律底稿：rent-quote-skill/SKILL.md 六章结构+自检清单。

## 章节骨架

1. **结论先行**：总价 + 月付（引用服务端 payment_breakdown，不手工推算；手工推算仅允许在接口缺失时显式标注），一段讲完。
2. **产品与套餐价值说明**：套餐结构、适用房况、与替代档位的价值差异；价值表达与数字真实并行。
3. **物料清单分表**：按分类分表；逐条 SKU 来自 materials 接口；数量估算标「量房后调」；替代物料写明替换口径。
4. **付款方案对比**：全款 vs 租金分期 vs 贷款；selected_rent_period 传 period_code（先查 options/payment）；逐方案总价/月付引用服务端口径。
5. **服务承诺与流程**：量房→出单→施工流程与时间线（按业务实际，不编服务条款）。
6. **风险与待确认项**：增项版本未覆盖项显式披露「该增项暂不可报」（v0.7 增项边界）；待确认字段逐条列明。
7. **口径与假设**：显式假设登记；未做事项（未量房、未确认拆改物料覆盖等）。

## 硬门（发单前逐项过，任一不过不得发出）

- numbers-match：逐条 totalPrice=quantity×unitPrice；totalAmount=小计之和；回读 GET quote/:id 三项全过；
- SKU 来源：物料必须来自 materials 接口回执；
- 增项合法性：extra_items 挂标准分类且 material_code 属当前城市/产品/版本；
- 参数全量显式传：recalculate 不沿用付款参数；options 分页 limit≤500；
- 三态如实；writer 与 reviewer 不同会话，评审逐区域 located evidence。

## 软门

区间/取整换算就地标注；百分比用「约」；营销语气友好但不得与硬门数字冲突；无绝对路径、无凭据、无占位符。
