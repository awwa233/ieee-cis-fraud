# 讲义：D5 —— uid 用户重构（项目灵魂）

> 预排版版：开工当日按前一天战况微调。
> 今日一句话：从 59 万笔匿名交易里，拼出"人"。

## 新概念（60 秒每个）

1. **为什么重构用户**：交易是流，人是根。黑产打击、团伙识别、行为特征（D6）全部建立在"知道哪些交易是同一个人"之上。真实支付风控的第一步几乎都是这个。
2. **uid 思想**：没有用户 ID，就用"稳定的组合键"近似一个人——**card1（卡的标识）+ addr1（地区）+ P_emaildomain（邮箱域）** 三件套拼成一个字符串。单独用 card1 会撞车（D2 讲过），三件套一起，撞车率大降。
3. **重构质量要体检**：拼出来的 uid 好不好，看三个数——用户数、人均交易笔数、train/test 重叠率（重叠低 → D6 的聚合特征在测试集上威力打折，这是 Kaggle 名场面之一）。

## 零件表

```python
df["uid"] = df["card1"].astype(str) + "_" + df["addr1"].astype(str) + "_" + df["P_emaildomain"].astype(str)
# astype(str) = 转成文字才能用 + 拼接；"_" 是分隔符，防止 1_23 和 12_3 撞车
```

```python
df["uid"].nunique()                       # 重构出多少个"人"
df["uid"].value_counts().describe()       # 每人几笔交易的分布（count/mean/max...）
```

```python
df_test = pd.read_csv(".../test_transaction.csv", usecols=["card1","addr1","P_emaildomain"])
# 同样方法造 test 的 uid
```

```python
overlap = df_test["uid"].isin(df["uid"]).mean()   # test 的 uid 有多少在 train 见过（占行数比例）
```

## 任务 A：拼 uid + 体检（自己写）

1. 造 `uid` 列；
2. 体检三数：用户数 / 人均笔数分布（describe）/ 最大单用户笔数；
3. 想一句：人均 1.x 笔意味着什么？（多数"用户"只出现一次——聚合特征的弹药有限）

## 任务 B：train/test 重叠率（自己写）

test 表造 uid（注意 usecols 读得快），算：
1. test 中 uid 在 train 出现过的**行占比**；
2. test **不同 uid** 中在 train 见过的**占比**（两个口径都算，想想差别的含义）。

## 任务 C：活跃度与风险（拼图游戏）

1. `df["uid_count"] = df.groupby("uid")["TransactionID"].transform("count")` —— 每个用户多少笔（transform 新零件：和 agg 的区别——**agg 折叠成每组团，transform 保持原表行数**，结果直接贴回每一行）；
2. 按 uid_count 分桶（1 笔 / 2-3 笔 / 4-10 笔 / 10+ 笔，用 pd.cut），每桶欺诈率；
3. 结论：多笔交易的用户更危险还是更安全？

## 收工交付

1. 体检表数字 + 重叠率 + 活跃度结论，写 3 句话进 notebook；
2. 八股加 1 条：**Q：没有用户 ID 怎么重构用户？**（组合键思想 + 撞车 + 重叠率检验，用你自己的数字）；
3. commit：`feat: D5 uid 用户重构与体检`；
4. 回来交：三组数字 + 结论 → 验收拷打（预告：transform 和 agg 的区别必考）。
