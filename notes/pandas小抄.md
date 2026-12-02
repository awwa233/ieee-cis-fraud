# pandas 小抄（活文档：每弄懂一个新语法就记一条）

> 用途导向：想干什么 → 用什么。开工前扫一眼唤醒记忆。

## 读表 / 看表

```python
df = pd.read_csv("路径")                     # 读 csv（652MB 全表约 1-2 分钟）
df = pd.read_csv("路径", usecols=["isFraud"])  # 只读指定列（快捷姿势）
df.shape        # (行数, 列数)
len(df)         # 行数
df["col"].nunique()   # 这列有多少个不同值（基数）
df.head(10)     # 看前 10 行
```

## 筛选（mask 三兄弟：全是"一列 True/False 开关"）

```python
mask = df["isFraud"] == 1            # 比较 → 开关列
mask = df["id"].isin(df_id["id"])    # 在不在另一个表里 → 开关列
mask = df["a"].notna() & df["b"].notna()   # 且（&）；~mask 是取反
df[mask]                             # 方括号 + 开关 = 只留 True 的行
df[df["isFraud"] == 1]["TransactionAmt"]   # 里层产开关，外层筛行，再抽一列
```

## 分组统计

```python
df.groupby("col")["isFraud"].mean()          # 每组的欺诈率（透视表的行版）
df.groupby("col")["isFraud"].agg(["mean", "count"])   # 欺诈率+样本量一起看（防小样本陷阱）
df.groupby(["a", "b"])["isFraud"].mean()     # 两层分组
pd.crosstab(df["a"], df["b"], values=df["isFraud"], aggfunc="mean")
# 交叉表：把两列的值做所有不重复的组合摆成网格，每格统计落进去的样本（这里算欺诈率）；
# 不填 values 默认数个数。空组合是 NaN。= Excel 数据透视表
```

## 缺失

```python
df.isna().mean().sort_values(ascending=False).head(5)   # 缺失率 top5 流水线
df["col"].notna()          # 不是缺失 → 开关列（NaN 参与比较会出乱子，比较前必须先过滤！）
bool开关.sum()             # True 按 1 算，sum = True 的个数
```

## 分桶 / 造新列

```python
df["new_col"] = 表达式                       # 造新列
df["amt_bin"] = pd.cut(df["TransactionAmt"], [0, 50, 100, 200, 500, 1000, 10000, 100000])  # 切段
df["Week"] = df["TransactionDT"] // (7 * 86400)   # // 整除取商：第几周
df["hour"] = (df["TransactionDT"] % 86400) // 3600 # % 取余：一天之内的秒数 → 小时
```

## 排序取头

```python
x.sort_values(ascending=False)   # 降序（默认升序）
x.head(5)                        # 前 5
```

## 两表关联

```python
merged = df.merge(df_id, on="TransactionID", how="inner")
# on=关联键；inner=只留两边都配上的行（交集）；left=保住左表全部行，右边缺的填 NaN
```

## 时间

```python
df["date"] = pd.Timestamp("2017-12-01") + pd.to_timedelta(df["TransactionDT"], unit="s")
# 秒数偏移 → 真实日期（起点是社区考证的锚点）
```

## 画图（样板区）

```python
import matplotlib.pyplot as plt
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]   # 中文修复（notebook 顶部设一次）
plt.rcParams["axes.unicode_minus"] = False

x.plot(kind="line", title="标题", figsize=(8, 3), marker="o")   # 折线
x.plot(kind="bar", title="标题")                                 # 柱状
ax.hist(a, bins=100, alpha=0.5, density=True)   # 直方图：density=True 比形状不比个数
sns.heatmap(交叉表, annot=True, fmt=".3f", cmap="Reds")         # 热力图（import seaborn as sns）
```

## 造清单与切片（D4 补课）

```python
cols = ["a", "b"]
for i in range(1, 15):          # range 包左不包右：1..14
    cols.append(f"C{i}")        # f-string：数字嵌进字符串
df[c] = df[c].astype("category")   # 转类别类型（LightGBM 认）
X = df[cols]                       # 方括号放【列表】= 一次取多列；列表+列表=拼接
df.sort_values("t").iloc[:n]       # 排序后按位置切前 n 行；iloc[n:] = 第 n 行到结尾；先切行再取列
```

## 杂项常识

- notebook 变量跨 cell 存活；重启内核要重跑
- VS Code：Ctrl+S 随手存，`Shift+Enter` 跑 cell
- git：`git add .` 勾选 → `git commit -m "说明"` 快门；跑完就存，存了就 commit
- **一台电脑可以住多个 Python**（本机：D:\python 完好 ✅ / anaconda base 已烂 ❌）——pip 装包进的是"终端里的 python"，notebook 用的是"VS Code 选的内核"，**装包和运行必须是同一个**。报 "compiled using NumPy 1.x" = 环境地基错榫，修烂环境不如换好内核（2026-11-29 实战）。
