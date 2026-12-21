# 机器人操作纪律（bot-conventions）

> 包级约定，非接口全表。**接口细节（端点/字段/错误码全表）一律引用 `knowledge/shared/quote-bot/` 最新文档**（报价机器人-系统指令.md / 报价数据模型-Schema.json / API-调用说明.md）；后端更新只换共享文件，包不发版。BASE_URL `https://designdev.meizu.life`，Bearer 鉴权；token 只在 API-调用说明.md 内部流转，禁止写入包内其他文件或对外文档。

## 参数纪律（实测坑位）

1. **参数全量显式传**：recalculate 不沿用付款参数（实测陷阱）——每次重算都显式带全付款参数；
2. **层级先对再动手**：「煦风全案毛坯V1」类长名是**版本**不是产品；先 GET /options?city=X&product=Y 确认真实编码；
3. **selected_rent_period 传 period_code**：先查 options/payment，不传期数数字；
4. **options 分页聚合 limit≤500**；产品列表可能混入测试脏数据，按关键词过滤后只用真实产品名，脏数据不引用不复述；
5. **material_code 必须属当前城市/产品/版本**（extra_items 强校验）；版本无此物料即不能报（v0.7 拍板），不自造替代价。

## 错误码分流

- **422 类**：禁止重试创建——参数/校验错误，改参或改口径，不是网络问题；
- **间歇性「生成报价失败」**：重试一次，仍失败切手动 POST /quote 组包，不卡死；
- **PUT「更新失败」**：内容与存储完全一致时空变更拒绝——先回读确认数据无损，不当故障硬重试；
- 一次初始调用 + 至多两次有依据重试；不再改参数瞎试。

## 标准出单四步与回读

generate-quote 试探 → PUT /quote/:id 补完整 quotation_snapshot（categories 一步到位）→ **回读校验必过** → POST /pdf/:id。

回读 GET quote/:id 读 **`data.categories`**（不在 quotation_snapshot.categories），三项全过才算存上：
1. categories 包数/条数与提交一致；
2. totalAmount = 明细小计之和；
3. 逐条 totalPrice = quantity × unitPrice。

## 单据纪律

- 定稿后不可改；DELETE 仅草稿；测试单用完即删；
- 匹配空结果≠接口坏了：按「options 产品列表 → 版本列表 → 版本分类 → 版本过滤物料 → match-packages」逐层探，断点位置报给后端；
- 物料兜底：分类聚合（每类 200 条上限）+ 编码前缀过滤 + 模糊 q 搜索；无同名物料取最近似项并在 note 写明替换口径；数量估算标「量房后调」；
- bot 代建单据在备注声明默认归属；设计师归属按登录账号解析（UC sub）。

## 回归基准

#7411（煦风全案毛坯V1/85.5㎡/3居/18期0首付/4增项/¥97,114.13）：建包后按同参数重跑 generate-quote+recalculate 比对。建包当天先 GET options/match-packages 冒烟验证共享文档与接口一致，再收编。
