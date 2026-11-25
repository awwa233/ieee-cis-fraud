# 特征清单（单一事实来源：所有 notebook 从这里取，改清单只改这个文件）
# 用法：在 notebook 里写  %run ../src/feat_list.py   （%run = 把这个文件的代码原地执行一遍）

# ---- D4 原始特征 ----
num_cols = ["TransactionAmt", "TransactionDT", "card1", "card2", "card3", "card5", "addr1", "dist1"]
for i in range(1, 15):              # C1~C14
    num_cols.append(f"C{i}")
for i in range(1, 16):              # D1~D15
    num_cols.append(f"D{i}")

cat_cols = ["ProductCD", "card4", "card6", "P_emaildomain", "R_emaildomain"]
feat_cols = num_cols + cat_cols     # v1：D4 基线

# ---- D6 新增特征 ----
new_cols_agg = ["uid_amt_mean", "uid_amt_std", "uid_txn_cnt", "amt_vs_user"]
new_cols_all = new_cols_agg + ["uid_seq", "card1_freq", "ghost"]
feat_v2 = feat_cols + new_cols_all  # v2：D6 全量
