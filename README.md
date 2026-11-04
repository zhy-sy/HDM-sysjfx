# 基于阿里天池 UserBehavior 数据的电商用户行为与转化分析

> 《商业数据分析》期末大作业项目

## 一、项目简介

本项目以阿里天池公开的「淘宝用户购物行为数据集 UserBehavior」为数据源，完成从
**数据获取 → 清洗治理 → 商业分析建模 → 全 Python 可视化 → Streamlit 交互大屏**的
端到端商业数据分析流程，产出业务洞察与可落地的运营建议。

## 二、数据来源与合规声明

| 项目 | 说明 |
|---|---|
| 数据集名称 | 淘宝用户购物行为数据集 UserBehavior |
| 数据源 URL | https://tianchi.aliyun.com/dataset/649 |
| 获取方式 | 天池官网「下载」按钮官方下载（非爬虫） |
| 获取日期 | 2026-10-29 |
| 授权 / License | 阿里天池公开数据集，仅限教学研究使用 |
| 数据规模 | 约 100 万随机用户，2017-11-25 ~ 2017-12-03 共 9 天行为记录 |
| 字段 | user_id, item_id, category_id, behavior_type, timestamp |

> 合规声明：本项目未使用任何爬虫、Selenium、模拟登录等手段，数据来自天池官方页面
> 提供的一次性 CSV 文件下载。

## 三、目录结构

```
商业数据分析期末作业/
├── data/
│   ├── raw/            # 原始数据：把下载的 UserBehavior.csv 放这里
│   └── clean/         # 清洗后的数据 + schema 说明
├── scripts/
│   ├── 01_load.py      # 加载原始数据、加表头、导出
│   ├── 02_clean.py     # 缺失/重复/异常/时间戳/类型治理
│   ├── 03_analysis.py # 漏斗、同期群留存、帕累托、时段、关联规则、预测
│   ├── 04_visuals.py  # 模板复现图 + 业务模型图
│   └── 05_dashboard.py # Streamlit 交互大屏
├── outputs/
│   ├── figures/       # 所有 PNG 图表（fig01_xxx.png ...）
│   └── tables/         # 结果表 CSV
├── docs/               # 期末论文、合规声明
├── requirements.txt
├── run_all.py          # 一键复现入口
└── README.md
```

## 四、一键复现步骤

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 把天池下载的 UserBehavior.csv 放到 data/raw/ 目录下

# 3. 一键跑完：加载 → 清洗 → 分析 → 出图
python run_all.py

# 4. 启动交互大屏
streamlit run scripts/05_dashboard.py
```

## 五、商业分析模型清单

| 模型 | 作用 | 对应图 |
|---|---|---|
| 转化漏斗分析 | 浏览→收藏→加购→购买的转化损耗 | fig_funnel |
| 同期群留存分析 | 按首日活跃用户分组的次日留存热力图 | fig_cohort |
| 帕累托 / ABC | 购买用户贡献度二八分布 | fig_pareto |
| 时段活跃分析 | 24小时 / 星期行为规律 | fig_hour / fig_weekday |
| Apriori 关联规则 | 类目共现购买规则 | fig_association |
| Prophet 时间序列预测 | 每日 PV/UV 未来走势 + 95%置信区间 | fig_forecast |

## 六、图表索引

见 `outputs/figures/` 与论文附录 C。

## 七、分工说明

独立完成（或：___ 与 ___ 合作，见论文署名页）。
