# -*- coding: utf-8 -*-
"""
04_visuals.py  第四步：全 Python 出图
- 模板复现类 ≥10 种（折线/柱状/饼/堆积柱/条形/面积/散点/雷达/箱线/双轴）
- 业务模型类 ≥6 张（漏斗/同期群热力/帕累托/时段/预测带置信区间）
全部保存到 outputs/figures/，160dpi，中文正常，统一命名 figNN_xxx.png
"""
import warnings
warnings.filterwarnings("ignore")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from common import TAB_DIR, FIG_DIR, COLORS, setup_chinese_font

setup_chinese_font()


def safe(name):
    """安全读表，文件不存在返回 None。"""
    f = TAB_DIR / name
    if f.exists():
        return pd.read_csv(f)
    print(f"  [跳过] 缺少 {name}")
    return None


# ---------- fig01 折线图：每日 PV/UV 趋势 ----------
def fig01_daily_trend():
    df = safe("daily_uv.csv")
    if df is None: return
    df.columns = ["date", "uv"]
    df["date"] = pd.to_datetime(df["date"])
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(df["date"], df["uv"], marker="o", color=COLORS["main"], linewidth=2, label="每日活跃用户UV")
    ax.fill_between(df["date"], df["uv"], alpha=0.15, color=COLORS["main"])
    ax.set_title("fig01  每日活跃用户数(UV)趋势", fontsize=14, fontweight="bold")
    ax.set_xlabel("日期"); ax.set_ylabel("UV（人）")
    ax.grid(alpha=0.3); ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig01_daily_trend.png"); plt.close(fig)
    print("  fig01 折线图 完成")


# ---------- fig02 柱状图：四类行为总量 ----------
def fig02_behavior_bar():
    df = safe("hour_activity.csv")  # 复用：按 hour 汇总后求和
    if df is None: return
    totals = df[["pv", "fav", "cart", "buy"]].sum()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    colors = [COLORS[t] for t in totals.index]
    bars = ax.bar([{"pv": "浏览", "fav": "收藏", "cart": "加购", "buy": "购买"}[t] for t in totals.index],
                  totals.values, color=colors)
    for b, v in zip(bars, totals.values):
        ax.text(b.get_x() + b.get_width()/2, v, f"{v/10000:.1f}万", ha="center", va="bottom")
    ax.set_title("fig02  四类用户行为总量对比", fontsize=14, fontweight="bold")
    ax.set_ylabel("行为次数")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig02_behavior_bar.png"); plt.close(fig)
    print("  fig02 柱状图 完成")


# ---------- fig03 饼图：行为占比 ----------
def fig03_behavior_pie():
    df = safe("hour_activity.csv")
    if df is None: return
    totals = df[["pv", "fav", "cart", "buy"]].sum()
    fig, ax = plt.subplots(figsize=(6.5, 6.5))
    ax.pie(totals.values, labels=["浏览", "收藏", "加购", "购买"],
           autopct="%1.1f%%", colors=[COLORS[t] for t in totals.index],
           startangle=90, wedgeprops=dict(edgecolor="white"))
    ax.set_title("fig03  用户行为结构占比", fontsize=14, fontweight="bold")
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig03_behavior_pie.png"); plt.close(fig)
    print("  fig03 饼图 完成")


# ---------- fig04 堆积柱状图：每日各行为 ----------
def fig04_stacked():
    df = safe("weekday_activity.csv")  # 用 weekday 数据做堆积示例
    if df is None: return
    fig, ax = plt.subplots(figsize=(9, 4.5))
    bottom = np.zeros(len(df))
    for t, label in [("pv", "浏览"), ("fav", "收藏"), ("cart", "加购"), ("buy", "购买")]:
        ax.bar(df.index, df[t], bottom=bottom, label=label, color=COLORS[t])
        bottom += df[t].values
    ax.set_title("fig04  一周内各类行为堆积分布", fontsize=14, fontweight="bold")
    ax.set_ylabel("行为次数"); ax.legend(); ax.grid(axis="y", alpha=0.3)
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig04_stacked_weekday.png"); plt.close(fig)
    print("  fig04 堆积柱状图 完成")


# ---------- fig05 横向条形图：TOP10 类目 ----------
def fig05_top_cat():
    df = safe("top_categories.csv")
    if df is None: return
    fig, ax = plt.subplots(figsize=(9, 5))
    df = df.sort_values("购买次数")
    ax.barh(df["category_id"].astype(str), df["购买次数"], color=COLORS["main"])
    ax.set_title("fig05  购买次数 TOP10 商品类目", fontsize=14, fontweight="bold")
    ax.set_xlabel("购买次数")
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig05_top_categories.png"); plt.close(fig)
    print("  fig05 条形图 完成")


# ---------- fig06 面积图：每日 UV ----------
def fig06_area():
    df = safe("daily_uv.csv")
    if df is None: return
    df.columns = ["date", "uv"]; df["date"] = pd.to_datetime(df["date"])
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.fill_between(df["date"], df["uv"], color=COLORS["fav"], alpha=0.5)
    ax.plot(df["date"], df["uv"], color=COLORS["main"])
    ax.set_title("fig06  每日活跃用户 UV 面积图", fontsize=14, fontweight="bold")
    ax.set_ylabel("UV"); ax.grid(alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig06_daily_uv_area.png"); plt.close(fig)
    print("  fig06 面积图 完成")


# ---------- fig07 散点图：用户购买次数分布 ----------
def fig07_scatter():
    df = safe("pareto_users.csv")
    if df is None: return
    sub = df.sample(min(500, len(df)), random_state=42)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(sub["购买用户(按次数降序)"], sub["购买次数"], s=10, alpha=0.5, color=COLORS["cart"])
    ax.set_title("fig07  单个用户购买次数分布散点", fontsize=14, fontweight="bold")
    ax.set_xlabel("用户（按购买次数降序）"); ax.set_ylabel("购买次数")
    ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig07_scatter_buy.png"); plt.close(fig)
    print("  fig07 散点图 完成")


# ---------- fig08 同期群留存热力图 ----------
def fig08_cohort():
    df = safe("cohort_retention.csv")
    if df is None: return
    df = df.set_index(df.columns[0])
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.heatmap(df * 100, annot=True, fmt=".0f", cmap="Blues", ax=ax,
                cbar_kws={"label": "留存率(%)"})
    ax.set_title("fig08  活跃用户同期群留存热力图（%）", fontsize=14, fontweight="bold")
    ax.set_xlabel("距离首次活跃天数"); ax.set_ylabel("首次活跃日(cohort)")
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig08_cohort_heatmap.png"); plt.close(fig)
    print("  fig08 热力图 完成")


# ---------- fig09 转化漏斗 ----------
def fig09_funnel():
    df = safe("funnel.csv")
    if df is None: return
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = [COLORS["pv"], COLORS["fav"], COLORS["cart"], COLORS["buy"]]
    y_pos = range(len(df))[::-1]  # 浏览在最上面
    maxv = df["用户数"].max()
    for y, (name, v, c) in zip(y_pos, zip(df["环节"], df["用户数"], colors)):
        ax.barh(y, v, color=c, height=0.6)
        # 数值标在条形右端外面，不会被截断
        ax.text(v + maxv * 0.01, y, f"{name}：{v:,}人 ({v/maxv*100:.1f}%)",
                va="center", fontsize=11)
    ax.set_yticks([])
    ax.set_xlim(0, maxv * 1.35)
    ax.set_title("fig09  浏览→收藏→加购→购买 转化漏斗", fontsize=14, fontweight="bold")
    ax.set_xlabel("用户数")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig09_funnel.png"); plt.close(fig)
    print("  fig09 漏斗图 完成")


# ---------- fig10 帕累托图（双轴） ----------
def fig10_pareto():
    df = safe("pareto_users.csv")
    if df is None: return
    step = max(1, len(df) // 100)
    sub = df.iloc[::step]
    fig, ax1 = plt.subplots(figsize=(9, 5))
    ax1.bar(sub["购买用户(按次数降序)"], sub["购买次数"], color=COLORS["main"], alpha=0.7)
    ax1.set_ylabel("购买次数", color=COLORS["main"])
    ax2 = ax1.twinx()
    ax2.plot(sub["购买用户(按次数降序)"], sub["累计贡献占比"] * 100,
             color=COLORS["accent"], linewidth=2, marker="o", markersize=3)
    ax2.axhline(80, color="gray", linestyle="--", alpha=0.6)
    ax2.set_ylabel("累计贡献占比(%)", color=COLORS["accent"]); ax2.set_ylim(0, 105)
    ax1.set_title("fig10  购买用户贡献度帕累托图", fontsize=14, fontweight="bold")
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig10_pareto.png"); plt.close(fig)
    print("  fig10 帕累托图 完成")


# ---------- fig11 雷达图：24h 行为 ----------
def fig11_radar():
    df = safe("hour_activity.csv")
    if df is None: return
    angles = np.linspace(0, 2 * np.pi, 24, endpoint=False).tolist()
    angles += angles[:1]
    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    for t, c in [("pv", COLORS["pv"]), ("buy", COLORS["buy"])]:
        v = df[t].values / df[t].max()
        v = list(v) + [v[0]]
        ax.plot(angles, v, label=t, color=c, linewidth=2)
        ax.fill(angles, v, color=c, alpha=0.15)
    ax.set_xticks(angles[:-1]); ax.set_xticklabels([str(h) for h in range(24)], fontsize=8)
    ax.set_title("fig11  24小时浏览/购买强度雷达图", fontsize=14, fontweight="bold")
    ax.legend(["浏览pv", "购买buy"])
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig11_hour_radar.png"); plt.close(fig)
    print("  fig11 雷达图 完成")


# ---------- fig12 星期分布柱状 ----------
def fig12_weekday():
    df = safe("weekday_activity.csv")
    if df is None: return
    fig, ax = plt.subplots(figsize=(9, 4.5))
    x = np.arange(len(df)); w = 0.2
    for i, (t, c) in enumerate([("pv", COLORS["pv"]), ("fav", COLORS["fav"]),
                                 ("cart", COLORS["cart"]), ("buy", COLORS["buy"])]):
        ax.bar(x + i * w, df[t], width=w, label={"pv": "浏览", "fav": "收藏",
                                                 "cart": "加购", "buy": "购买"}[t], color=c)
    ax.set_xticks(x + 1.5 * w); ax.set_xticklabels(df.index)
    ax.set_title("fig12  一周内各行为次数分组柱状图", fontsize=14, fontweight="bold")
    ax.set_ylabel("次数"); ax.legend(); ax.grid(axis="y", alpha=0.3)
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig12_weekday_bar.png"); plt.close(fig)
    print("  fig12 分组柱状图 完成")


# ---------- fig13 预测图（带置信区间） ----------
def fig13_forecast():
    daily = safe("daily_uv.csv"); fc = safe("forecast_daily.csv")
    if daily is None or fc is None: return
    daily.columns = ["date", "uv"]; daily["date"] = pd.to_datetime(daily["date"])
    fc["date"] = pd.to_datetime(fc["date"])
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(daily["date"], daily["uv"], marker="o", color=COLORS["main"], label="历史UV")
    ax.plot(fc["date"], fc["forecast_uv"], marker="s", color=COLORS["accent"], label="预测UV")
    ax.fill_between(fc["date"], fc["lower"], fc["upper"], color=COLORS["accent"], alpha=0.2,
                    label="95%置信区间")
    ax.axvline(daily["date"].max(), color="gray", linestyle="--", alpha=0.6)
    ax.set_title("fig13  每日UV预测（含95%置信区间）", fontsize=14, fontweight="bold")
    ax.set_ylabel("UV"); ax.legend(); ax.grid(alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig13_forecast.png"); plt.close(fig)
    print("  fig13 预测图 完成")


# ---------- fig14 箱线图：每小时 pv 分布 ----------
def fig14_box():
    df = safe("hour_activity.csv")
    if df is None: return
    fig, ax = plt.subplots(figsize=(9, 4.5))
    sns.boxplot(data=df[["pv", "fav", "cart", "buy"]], ax=ax,
                palette=[COLORS[t] for t in ["pv", "fav", "cart", "buy"]])
    ax.set_xticklabels(["浏览", "收藏", "加购", "购买"])
    ax.set_title("fig14  四类行为每小时分布箱线图", fontsize=14, fontweight="bold")
    ax.set_ylabel("每小时行为次数")
    fig.tight_layout(); fig.savefig(FIG_DIR / "fig14_box_hour.png"); plt.close(fig)
    print("  fig14 箱线图 完成")


def main():
    print("开始出图 ...")
    fig01_daily_trend(); fig02_behavior_bar(); fig03_behavior_pie()
    fig04_stacked(); fig05_top_cat(); fig06_area()
    fig07_scatter(); fig08_cohort(); fig09_funnel()
    fig10_pareto(); fig11_radar(); fig12_weekday()
    fig13_forecast(); fig14_box()
    print(f"全部图表已输出到 {FIG_DIR}")


if __name__ == "__main__":
    main()
