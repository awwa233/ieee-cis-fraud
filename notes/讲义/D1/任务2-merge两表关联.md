# 讲义：任务 2 —— merge 两表关联（D1 单元）

> 目标：算出 identity 覆盖率；加分题：有/无设备信息的两组交易欺诈率对比。

## 背景

`train_identity.csv` = 设备与数字身份信息（手机型号、浏览器、数字指纹）。
只有**部分交易**能对上号。把设备表拼到交易表上 = 所有后续分析的地基。
逻辑等同 Excel 的 vlookup：按流水号把右表的列匹配到左表。

## 零件表（3 个）

```python
df_id = pd.read_csv("C:/Users/awwa/Desktop/实习面试准备/风控岗准备/ieee-cis-fraud/data/train_identity.csv")
```
读第二张表（26MB，秒读）。

```python
merged = df.merge(df_id, on="TransactionID", how="inner")
```
按 `TransactionID`（流水号）拼表。
- `on="TransactionID"`：拼表依据的**键**——两表共有的列；
- `how="inner"`：只保留**两边都配对成功**的行（交集），没配上的掉出结果。

```python
len(merged) / len(df)
```
覆盖率 = 配对成功行数 ÷ 总行数。

## 仿写练习（先做，自检）

1. `len(merged)` → 应为 **144233**
2. `merged.shape` → 应为 **(144233, 433)**
   列数验算：交易表 394 + 设备表 41 − 共有键 1 = 433

## 正式任务（空 cell 独立敲）

算出 identity 覆盖率。预期 **0.24 左右**（约四分之一交易有设备信息）。

## 加分题（选做）

"有设备信息"和"没设备信息"的交易，欺诈率一样吗？新零件：

```python
mask = df["TransactionID"].isin(df_id["TransactionID"])  # 一列 True/False：每笔交易有没有设备信息
df[mask]   # 方括号里放 True/False 列 = 只留 True 的行（筛选！新技能）
df[~mask]  # ~ 是取反，只留 False 的行
```

对这两组各算一次 `["isFraud"].mean()`。**不给预期数**——跑出来什么就是什么，
这就是你第一条"能讲的数据故事"的雏形。

## 收尾

```bash
git add .
git commit -m "feat: 任务2 identity覆盖率"
```
