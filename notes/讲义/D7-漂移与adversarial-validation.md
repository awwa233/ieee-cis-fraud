# 讲义：D7 —— 概念漂移与 adversarial validation

> 预排版版：开工当日按前一天战况微调。
> 今日一句话：让两个模型互相对抗——一个冒充"未来的数据"，一个负责抓"哪个特征变了"。

## 新概念（60 秒每个）

1. **adversarial validation（对抗验证）**：把 train 和 test 拼起来打标签（train=0，test=1），训练一个分类器去"猜哪行来自 test"。
   - 猜不太准（AUC≈0.5）→ train 和 test 分布接近，安心；
   - 猜得很准（AUC 高）→ 两者分布有系统性差异 = **漂移实锤**，并且这个分类器的**特征重要性直接点名哪些特征在漂**。
2. **为什么这招在风控面试是必杀技**：它把抽象的"漂移"变成可执行的三步——检测（AV 的 AUC）、定位（drifting 特征 topN）、决策（丢弃/降权/时间验证）。你能讲出这三步，就把 90% 的候选人甩在身后。
3. **已知剧透**：这套数据的 test 在时间上排在 train 后面，所以 TransactionDT 会是头号"告密者"——做 AV 前要把它（以及它的衍生列 Week/Day/hour/date）排除，否则你只是在重新发现"时间不同"。

## 零件表

```python
av = pd.concat([X_tr_all, X_te_all])          # 拼两表（列对齐）
av_label = np.concatenate([np.zeros(len(X_tr_all)), np.ones(len(X_te_all))])
# np.zeros(n) = n 个 0；concatenate = 拼接数组 → 标签：0=来自train，1=来自test
```

（np 需要导入：`import numpy as np` —— numpy 是 pandas 的底层数学库，今天正式见面）

```python
# 和 D4 一样的三行召唤术，训练 av 模型后：
roc_auc_score(av_label, av_pred)              # 越接近 0.5 越安
av_imp = pd.Series(model.feature_importances_, index=av.columns).sort_values(ascending=False)
av_imp.head(10)                               # 漂移特征黑名单
```

## 任务 A：准备对抗数据（自己写）

1. test_transaction 读入 D6 用过的全部特征列（数值 + 类别转 category，和 train 一致）；
2. 排除时间系特征（TransactionDT 及衍生列）——**写一句注释说明为什么**；
3. 拼接 + 打标签（零件表）。

## 任务 B：训练对抗模型（样板组装）

三行召唤术 → AV 的 AUC + 漂移 top10。预期 AUC 明显高于 0.5（这套数据 test 时间靠后，漂移是真实存在的）——量出是多少。

## 任务 C：决策实验（工程师的收尾）

拿 D6 最优特征集，做对照：

| 模型输入 | 时间切分 AUC |
|---|---|
| 全部特征 | （D6 的数） |
| 去掉漂移 top3 特征 | |
| 去掉漂移 top5 特征 | |

结论：去掉漂移特征是涨是跌？（两种结局都正常：去掉真漂移特征→测试集更稳；去掉的是有效信息→当场掉点。**数据说了算，你只负责汇报**。）

## 收工交付

1. AV-AUC + 漂移黑名单 + 决策实验对照表 + 3 句结论；
2. 八股加 1 条：**Q：adversarial validation 是什么、三步怎么走？**（用自己的 AUC 数字）；
3. commit：`feat: D7 对抗验证与漂移决策`；
4. 回来交：三样 → 验收拷打（预告：AV 的 AUC 高，为什么反而是"好消息+坏消息"各一条？）。
