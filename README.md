# IEEE-CIS 交易反欺诈检测

基于 Kaggle [IEEE-CIS Fraud Detection](https://www.kaggle.com/c/ieee-fraud-detection/data)（Vesta 提供的真实线上交易数据）构建支付反欺诈模型的完整风控项目。

## 数据

- `train_transaction.csv`：约 59 万笔交易 × 394 特征（card/addr/C/D/M/V 系列等），测试集在时间上晚于训练集
- `train_identity.csv`：约 14.4 万条设备/身份信息（约 24% 交易可关联）
- 目标变量 `isFraud`，欺诈率约 3.5%

## 项目结构

```
data/         # 原始数据（.gitignore 排除）
notebooks/    # 按阶段的分析与建模 notebook
src/          # 可复用模块（特征工程、评估等）
```

## 方法路线

- [ ] D1 数据认识与业务含义梳理
- [ ] D2 EDA：欺诈率时间趋势、金额分布、基数字分析
- [ ] D3 EDA：欺诈率剖面与数据故事
- [ ] D4 Baseline：LightGBM + KS/AUC/PR-AUC + 时间切分 vs 随机切分对照
- [ ] D5 uid 用户重构
- [ ] D6 聚合与速度特征
- [ ] D7 概念漂移与 adversarial validation
- [ ] D8 不平衡处理 + 拦截率-误伤率策略 + WOE/IV 分析
- [ ] D9 SHAP 解释与个案审理报告
- [ ] D10 报告与总结

## 主要结论

（进行中，完成后更新）

## 复现

```
pip install pandas scikit-learn lightgbm matplotlib seaborn jupyter
```

数据需从 Kaggle 竞赛页面下载（需同意比赛条款），放入 `data/` 目录。
