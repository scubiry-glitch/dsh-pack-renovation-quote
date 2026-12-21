---
name: renovation-interview
description: 客户需求访谈整理：接收人工访谈逐字稿，抽取结构化 interview-record.json；缺参生成补问清单向业务方追问，冲突信息进待确认项，不擅自取值。
---

# 客户需求访谈整理（renovation-interview）

本技能属于装修报价领域包（renovation-quote）。技能 1，是全流程唯一交接契约的生产者。

## 交互形态（v0.7 拍板）

**人工访谈、逐字稿整理**：客户逐字稿（飞书对话/录音转写文本）由业务方发到会话，助手解析成结构化记录；**不直接向终端客户问答**。缺参时生成一轮清单式补问（逐项编号，能给选项的给选项），交业务方转达；业务方明确「不知道/先按默认」时登记为显式假设。

## 抽取字段（schema 见 references/interview-record.schema.json）

city / product / version（「煦风全案毛坯V1」这类长名是**版本**不是产品，先确认层级）/ area（建筑或套内注明）/ room_count / house_status（毛坯/老旧/局部改造）/ decoration_type / property_code / payment_method（全款/租金分期期数/贷款）/ extra_items 意愿 / 待确认项。

## 纪律

1. **冲突不取值**：逐字稿内面积、居室、房况互相矛盾时，全部版本进「待确认项」，标明冲突来源，不替客户选。
2. **登记显式假设**：口头/估计口径标「业务方提供，待核实」。
3. **一轮补问**：缺口合并为一次清单提问，不挤牙膏式反复追问。
4. **schema 完整性自检**：交付前对照 schema 校验必填字段与版本化字段名；破坏性 schema 变更须五技能同步。
5. **三态**：逐字稿缺失某维度信息≠客户不要，一律「待确认」，不擅自填默认值。

## 产物

`interview-record.json`（唯一交接契约，供资管测算 t2 与方案报告 t3 消费；文件级 schema 见 references/interview-record.schema.json）。
