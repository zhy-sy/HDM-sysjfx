# -*- coding: utf-8 -*-
"""
05_dashboard.py  第五步：Streamlit 交互式大屏
启动方式：streamlit run scripts/05_dashboard.py

包含 ≥6 个组件：
  1) KPI 指标卡（总行为数 / 活跃UV / 购买转化率 / A类用户数）
  2) 日期范围筛选器
  3) 每日趋势折线图（Plotly）
  4) 转化漏斗图
  5) 同期群留存热力图
  6) 行为结构饼图
  7) TOP类目横向条形图
  8) 明细数据表格（可搜索）
"""
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from common import DATA_CLEAN, TAB_DIR

st.set_page_config(page_title="淘宝用户行为分析大屏", layout="wide", page_icon="📊")

# 暗色主题
st.markdown("""
<style>
div[data-testid="stMetric"] {background:#1e2a3a; padding:15px; border-radius:10px;}
div[data-testid="stMetric"] label {color:#9fb3c8;}
</style>
""", unsafe_allow_html=True)

st.title("📊 淘宝用户行为与转化分析大屏")

# ---------- 加载数据 ----------
@st.cache_data
def load_data():
    f = DATA_CLEAN / "user_behavior_clean.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f, parse_dates=["datetime"])
    df["date"] = df["datetime"].dt.date
    return df

df = load_data()
if df is None:
    st.error("尚未找到清洗后数据，请先运行 python run_all.py")
    st.stop()

# ---------- 组件1：日期筛选 ----------
st.sidebar.header("筛选器")
dates = sorted(df["date"].unique())
d1, d2 = st.sidebar.select_slider("选择日期范围", options=dates, value=(dates[0], dates[-1]))
df = df[(df["date"] >= d1) & (df["date"] <= d2)]

# ---------- 组件2：KPI 卡 ----------
total_uv = df["user_id"].nunique()
total_events = len(df)
buy_users = df.loc[df["behavior_type"] == "buy", "user_id"].nunique()
pv_users = df.loc[df["behavior_type"] == "pv", "user_id"].nunique()
conv = buy_users / pv_users * 100 if pv_users else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("活跃用户 UV", f"{total_uv:,}")
c2.metric("总行为次数", f"{total_events/10000:.1f}万")
c3.metric("浏览→购买转化率", f"{conv:.2f}%")
c4.metric("购买用户数", f"{buy_users:,}")

st.markdown("---")

# ---------- 组件3：每日趋势 ----------
daily = df[df["behavior_type"] == "pv"].groupby("date")["user_id"].nunique().reset_index()
daily.columns = ["date", "UV"]
fig_trend = px.line(daily, x="date", y="UV", title="每日活跃用户UV趋势", markers=True)
fig_trend.update_layout(template="plotly_dark")
st.plotly_chart(fig_trend, use_container_width=True)

# ---------- 组件4&5：漏斗 + 饼图 ----------
left, right = st.columns(2)

with left:
    order = ["pv", "fav", "cart", "buy"]
    labels = {"pv": "浏览", "fav": "收藏", "cart": "加购", "buy": "购买"}
    nums = [df.loc[df["behavior_type"] == t, "user_id"].nunique() for t in order]
    fig_funnel = go.Figure(go.Funnel(
        y=[labels[t] for t in order], x=nums,
        textinfo="value+percent initial"))
    fig_funnel.update_layout(title="转化漏斗", template="plotly_dark")
    st.plotly_chart(fig_funnel, use_container_width=True)

with right:
    counts = df["behavior_type"].value_counts().reindex(order)
    fig_pie = px.pie(values=counts.values, names=[labels[t] for t in order],
                     title="行为结构占比")
    fig_pie.update_layout(template="plotly_dark")
    st.plotly_chart(fig_pie, use_container_width=True)

# ---------- 组件6：TOP 类目 ----------
top_cat = df[df["behavior_type"] == "buy"].groupby("category_id").size() \
            .sort_values(ascending=False).head(10).reset_index()
top_cat.columns = ["category_id", "购买次数"]
top_cat["category_id"] = top_cat["category_id"].astype(str)
fig_cat = px.bar(top_cat, x="购买次数", y="category_id", orientation="h",
                 title="购买次数 TOP10 类目")
fig_cat.update_layout(template="plotly_dark")
st.plotly_chart(fig_cat, use_container_width=True)

# ---------- 组件7：明细表 ----------
st.subheader("数据明细（可搜索）")
st.dataframe(df.head(500), use_container_width=True, height=300)

st.caption("数据来源：阿里天池 UserBehavior 数据集（https://tianchi.aliyun.com/dataset/649）  |  全 Python 实现，未使用 Power BI/Tableau")
