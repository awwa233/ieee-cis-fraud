# 讲义：D8 —— 不平衡处理 + 拦截-误伤策略 + WOE/IV 补课

> 预排版版：开工当日按前一天战况微调。
> 今日一句话：从"模型打分"走到"业务决策"——阈值怎么切、误伤怎么算，风控的灵魂一天。顺带补上信贷八股的 WOE/IV。

## 新概念（60 秒每个）

1. **模型只打分，策略来开枪**：预测出的 0.87 不是决策。切在 0.5 还是 0.9？每挪一格，一边多拦坏人、一边多冤枉好人。**拦截率（TPR）vs 误伤率（FPR）的交换关系就是 ROC 曲线本身**——你在 D4 已经算过它，今天把它翻译成业务话。
2. **不平衡的真相**：欺诈 3.5%，模型全预测"正常"也有 96.5% 准确率——所以**准确率在此毫无意义**，看的是 AUC/KS/PR-AUC。处理手段三选一实验：类别权重 / 欠采样 / 只调阈值。风控实战最常用第三种（GBDT 排序能力对不平衡相当皮实）。
3. **WOE/IV 60 秒版**：WOE = 某特征分箱内 `ln(坏样本占比 / 好样本占比)`——"这箱比平均水平坏多少倍"的对数；IV = 各箱 WOE 按差异加权求和——这个特征总共带了多少"分辨力"。你 D1 就做过分桶欺诈率，**加一个对数就是 WOE**。IV 经验值：<0.02 没用，0.1~0.5 强，>0.5 要警惕（可能泄漏或过拟合）。

## 零件表

```python
from sklearn.metrics import roc_curve
fpr, tpr, thr = roc_curve(y_va, pred)
plt.plot(fpr, tpr)                                   # ROC = 拦截-误伤交换曲线
```

```python
strategy = pd.DataFrame({"阈值": thr, "拦截率TPR": tpr, "误伤率FPR": fpr})
strategy[(strategy["误伤率FPR"] <= 0.01)]            # 业务约束下（误伤≤1%）能拦多少坏人？
```

```python
# 类别权重版模型（对照实验用）：
model_w = lgb.LGBMClassifier(n_estimators=300, learning_rate=0.05, class_weight="balanced")
```

```python
# WOE/IV（对单特征，如 TransactionAmt 的分桶）：
b = df.groupby("amt_bin")["isFraud"].agg(["mean", "count"])
b["bad"] = b["mean"] * b["count"]; b["good"] = b["count"] - b["bad"]
b["woe"] = np.log((b["bad"]/b["bad"].sum()) / (b["good"]/b["good"].sum()))
iv = ((b["bad"]/b["bad"].sum()) - (b["good"]/b["good"].sum())) * b["woe"]
print(iv.sum())                                      # 这个特征的 IV
```

## 任务 A：策略曲线（自己组装）

用 D6 最优模型的时间切分预测：画出 ROC；回答业务题——**误伤率压在 1% 以内时，能拦截百分之多少的欺诈？**（这就是面试里"模型怎么用"的标准答案：不报 AUC，报"1% 误伤换 X% 拦截"。）

## 任务 B：不平衡三对照

| 方案 | AUC | KS | 备注 |
|---|---|---|---|
| 原样 | | | |
| class_weight="balanced" | | | |
| 欠采样（正常交易随机抽到与欺诈 3:1） | | | |

结论：值不值得为它们多花钱？（预期：AUC/KS 变化很小——排序能力没变，变的是分数校准。说清楚这个区别是加分项。）

## 任务 C：WOE/IV 补课

对 TransactionAmt、card4、P_emaildomain 各算一个 IV，排个序。哪个特征 IV 最高？有没有 >0.5 的可疑分子？（比如 isFraud 的"邻居特征"——想一想什么情况下 IV 会高得离谱：泄漏！）

## 收工交付

1. 策略结论（1% 误伤换 X% 拦截）+ 三对照表 + IV 排序，各写一句结论；
2. 八股加 2 条：①为什么不平衡下准确率无意义、你实验里采样为什么没用（排序 vs 校准）②WOE/IV 定义与 IV 分档经验值；
3. commit：`feat: D8 策略曲线/不平衡对照/WOE-IV`；
4. 回来交：三样 → 验收拷打（预告：阈值 0.5 和"误伤 1%"两种切法，业务上各适合什么场景？）。
