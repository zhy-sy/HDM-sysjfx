# -*- coding: utf-8 -*-
"""
03_analysis.py  第三步：商业分析模型计算
输出结果表（CSV）到 outputs/tables/，画图在 04_visuals.py 完成。

包含模型：
  1) 转化漏斗      -> funnel.csv
  2) 同期群留存    -> cohort_retention.csv
  3) 帕累托/ABC    -> pareto_users.csv
  4) 时段活跃      -> hour_activity.csv, weekday_activity.csv
  5) 类目 TOP10    -> top_categories.csv
  6) Apriori 关联   -> association_rules.csv
  7) 时间序列预测  -> forecast_daily.csv, forecast_metrics.csv
"""
import warnings
warnings.filterwarnings("ignore")
import pandas as pd
import numpy as np
from common import DATA_CLEAN, TAB_DIR, BEHAVIOR_LABELS


def load_clean():
    f = DATA_CLEAN / "user_behavior_clean.csv"
    if not f.exists():
        raise FileNotFoundError("请先运行 02_clean.py")
    df = pd.read_csv(f, parse_dates=["datetime"])
    return df


# ---------- 1. 转化漏斗 ----------
def funnel(df):
    order = ["pv", "fav", "cart", "buy"]
    # 用「去重用户数」做漏斗（更有业务意义）
    users = {}
    for t in order:
        users[t] = df.loc[df["behavior_type"] == t, "user_id"].nunique()
    res = pd.DataFrame({
        "环节": [BEHAVIOR_LABELS[t] for t in order],
        "用户数": [users[t] for t in order],
    })
    # 相对上一步转化率
    res["较上一步转化率"] = (res["用户数"] / res["用户数"].shift(1)).fillna(1.0)
    # 相对最顶层 pv 的整体转化率
    res["相对浏览转化率"] = res["用户数"] / res.loc[0, "用户数"]
    res.to_csv(TAB_DIR / "funnel.csv", index=False, encoding="utf-8-sig")
    print("[模型1] 转化漏斗：\n", res.to_string(index=False))
    return res


# ---------- 2. 同期群留存 ----------
def cohort_retention(df):
    # 用「所有行为的活跃用户」做 cohort：首次活跃日分组，看后续每天是否回访
    act = df[["user_id", "datetime"]].copy()
    act["date"] = act["datetime"].dt.date
    first_act = act.groupby("user_id")["date"].min().rename("cohort_day")
    act = act.merge(first_act, on="user_id")
    act["days_after"] = (pd.to_datetime(act["date"]) -
                        pd.to_datetime(act["cohort_day"])).dt.days

    grouped = act.groupby(["cohort_day", "days_after"])["user_id"].nunique().reset_index()
    pivot = grouped.pivot(index="cohort_day", columns="days_after", values="user_id")
    cohort_size = pivot[0]
    retention = pivot.divide(cohort_size, axis=0)
    retention.to_csv(TAB_DIR / "cohort_retention.csv", encoding="utf-8-sig")
    print(f"[模型2] 活跃用户同期群留存矩阵 {retention.shape} 已保存")
    return retention


# ---------- 3. 帕累托 / ABC ----------
def pareto(df):
    buy = df[df["behavior_type"] == "buy"]
    user_buy_cnt = buy.groupby("user_id").size().sort_values(ascending=False)
    cum = user_buy_cnt.cumsum() / user_buy_cnt.sum()
    res = pd.DataFrame({
        "购买用户(按次数降序)": range(1, len(user_buy_cnt) + 1),
        "购买次数": user_buy_cnt.values,
        "累计贡献占比": cum.values,
    })
    # ABC 分类
    res["ABC等级"] = pd.cut(res["累计贡献占比"],
                            bins=[0, 0.8, 0.95, 1.0],
                            labels=["A类(核心)", "B类(重要)", "C类(一般)"])
    res.to_csv(TAB_DIR / "pareto_users.csv", index=False, encoding="utf-8-sig")
    n_a = (res["ABC等级"] == "A类(核心)").sum()
    print(f"[模型3] 帕累托：A类核心用户 {n_a} 人，贡献 {cum.iloc[min(n_a,len(cum))-1]*100:.1f}% 购买")
    return res


# ---------- 4. 时段活跃 ----------
def time_activity(df):
    hour = df.groupby(["hour", "behavior_type"]).size().unstack(fill_value=0)
    hour.to_csv(TAB_DIR / "hour_activity.csv", encoding="utf-8-sig")

    df["weekday"] = df["datetime"].dt.dayofweek  # 0=周一
    weekday = df.groupby(["weekday", "behavior_type"]).size().unstack(fill_value=0)
    weekday.index = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
    weekday.to_csv(TAB_DIR / "weekday_activity.csv", encoding="utf-8-sig")
    print("[模型4] 24小时活跃 & 星期分布已保存")
    return hour, weekday


# ---------- 5. 类目 TOP10 ----------
def top_categories(df):
    cat = df[df["behavior_type"] == "buy"] \
            .groupby("category_id").size() \
            .sort_values(ascending=False).head(10)
    res = cat.reset_index()
    res.columns = ["category_id", "购买次数"]
    res["category_id"] = res["category_id"].astype(str)
    res.to_csv(TAB_DIR / "top_categories.csv", index=False, encoding="utf-8-sig")
    print("[模型5] 购买次数 TOP10 类目已保存")
    return res


# ---------- 6. Apriori 关联规则 ----------
def association(df):
    try:
        from mlxtend.frequent_patterns import apriori, association_rules
        from mlxtend.preprocessing import TransactionEncoder
    except ImportError:
        print("[模型6] 未安装 mlxtend，跳过关联规则")
        return None

    buy = df[df["behavior_type"] == "buy"][["user_id", "datetime", "category_id"]].copy()
    buy["date"] = buy["datetime"].dt.date
    # 每个用户每天购买过的类目集合
    tx = buy.groupby(["user_id", "date"])["category_id"] \
            .apply(lambda s: list(set(s.astype(str)))).reset_index(drop=True)
    tx = tx[tx.apply(len) >= 2]  # 至少买过2个类目才有意义
    if len(tx) == 0:
        print("[模型6] 可关联交易过少，跳过")
        return None

    te = TransactionEncoder()
    arr = te.fit_transform(tx.tolist())
    dfx = pd.DataFrame(arr, columns=te.columns_)
    freq = apriori(dfx, min_support=0.005, use_colnames=True, max_len=2)
    if freq.empty:
        print("[模型6] 无频繁项集，跳过")
        return None
    rules = association_rules(freq, metric="lift", min_threshold=1.0)
    rules = rules.sort_values("lift", ascending=False).head(15)
    out = rules[["antecedents", "consequents", "support", "confidence", "lift"]].copy()
    out["antecedents"] = out["antecedents"].apply(lambda s: ",".join(s))
    out["consequents"] = out["consequents"].apply(lambda s: ",".join(s))
    out.to_csv(TAB_DIR / "association_rules.csv", index=False, encoding="utf-8-sig")
    print(f"[模型6] 关联规则 {len(out)} 条已保存")
    return out


# ---------- 7. 时间序列预测（每日 UV） ----------
def forecast(df):
    daily = df[df["behavior_type"] == "pv"].groupby(df["datetime"].dt.date)["user_id"].nunique()
    daily.index = pd.to_datetime(daily.index)
    daily.name = "uv"

    # 9 天数据：前 7 天训练，后 2 天回测
    train = daily.iloc[:7]
    test = daily.iloc[7:]

    try:
        from statsmodels.tsa.holtwinters import SimpleExpSmoothing
        model = SimpleExpSmoothing(train).fit(optimized=True)
        pred = model.forecast(len(test) + 2)  # 预测后2天 + 再往后2天演示
        # 95% 置信区间（用训练残差 std）
        resid_std = (train - model.fittedvalues).std()
    except Exception as e:
        print(f"[模型7] 平滑模型失败({e})，改用移动平均")
        pred = pd.Series([train.mean()] * (len(test) + 2),
                         index=pd.date_range(train.index[-1] + pd.Timedelta(days=1), periods=len(test) + 2))
        resid_std = train.std()

    # 回测误差
    mae = np.mean(np.abs(test.values - pred.iloc[:len(test)].values)) if len(test) else np.nan
    mape = np.mean(np.abs((test.values - pred.iloc[:len(test)].values) / test.values)) * 100 if len(test) else np.nan

    fc = pd.DataFrame({"date": pred.index, "forecast_uv": pred.values})
    fc["lower"] = fc["forecast_uv"] - 1.96 * resid_std
    fc["upper"] = fc["forecast_uv"] + 1.96 * resid_std
    fc.to_csv(TAB_DIR / "forecast_daily.csv", index=False, encoding="utf-8-sig")

    pd.DataFrame({
        "指标": ["MAE", "MAPE(%)", "训练天数", "回测天数"],
        "值": [round(mae, 2) if not np.isnan(mae) else "NA",
               round(mape, 2) if not np.isnan(mape) else "NA",
               len(train), len(test)]
    }).to_csv(TAB_DIR / "forecast_metrics.csv", index=False, encoding="utf-8-sig")

    daily.to_csv(TAB_DIR / "daily_uv.csv", encoding="utf-8-sig")
    print(f"[模型7] 每日UV预测完成，回测 MAPE={mape:.2f}%")
    return daily


def main():
    print("=" * 60)
    df = load_clean()
    print(f"[加载] 清洗后数据 {len(df):,} 行")
    print("=" * 60)
    funnel(df)
    cohort_retention(df)
    pareto(df)
    time_activity(df)
    top_categories(df)
    association(df)
    forecast(df)
    print("=" * 60)
    print("全部分析完成，结果表在 outputs/tables/")


if __name__ == "__main__":
    main()
