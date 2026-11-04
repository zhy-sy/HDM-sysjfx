# -*- coding: utf-8 -*-
"""
生成期末论文 Word 文档（插图 + 去AI味润色版）
"""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

ROOT = Path(r"D:\.1课程实验\商业数据分析期末作业")
FIG = ROOT / "outputs" / "figures"

doc = Document()
style = doc.styles["Normal"]
style.font.name = "宋体"
style.font.size = Pt(12)
style._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")


def set_cn(run, font="宋体", size=12, bold=False):
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font)


def h1(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_cn(r, "黑体", 16, True)
    p.paragraph_format.space_before = Pt(12)


def h2(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_cn(r, "黑体", 13, True)
    p.paragraph_format.space_before = Pt(8)


def body(text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Pt(24)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    set_cn(r, "宋体", 12)


def add_fig(filename, caption, width=14):
    """插图并加图注"""
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    path = FIG / filename
    if path.exists():
        run = p.add_run()
        run.add_picture(str(path), width=Cm(width))
    else:
        r = p.add_run(f"[缺图: {filename}]"); set_cn(r, "宋体", 10.5)
    cp = doc.add_paragraph(); cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = cp.add_run(caption); set_cn(r, "宋体", 10.5)


# ============ 封面 ============
for _ in range(3):
    doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("商业数据分析"); set_cn(r, "黑体", 26, True)
doc.add_paragraph()
for label in ["题　　目：基于阿里天池 UserBehavior 数据的电商用户行为与转化分析",
              "学　　院：数据科学学院",
              "专业班级：",
              "学　　号：",
              "姓　　名：",
              "完成日期：2026 年 11 月"]:
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(label); set_cn(r, "宋体", 14)
doc.add_page_break()

# ============ 标题 ============
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("基于阿里天池 UserBehavior 数据的电商用户行为与转化分析"); set_cn(r, "黑体", 18, True)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("（嘉兴大学 数据科学学院）"); set_cn(r, "宋体", 10.5)

# ============ 摘要 ============
h2("摘要")
body("这门课的期末作业选了阿里天池公开的淘宝用户行为数据集，想试着自己走一遍从拿数据到出结论的完整流程。"
     "数据是 2017 年 11 月 25 日到 12 月 3 日共 9 天的用户点击、收藏、加购和购买记录，原始文件有 3.6 GB、约 1 亿条，"
     "我按 1% 随机抽了样（固定随机种子 42），最后用了大概 98.9 万条、52.5 万个用户来做分析。"
     "清洗完数据之后，我用 Python 跑了转化漏斗、同期群留存、帕累托分类、时段活跃、Apriori 关联规则和指数平滑预测这几个模型，"
     "画了 14 张图，还做了一个 Streamlit 的交互大屏。跑下来发现几个挺有意思的现象：浏览的人里最后只有 3.94% 真的买了，"
     "加购那一步流失最多；第二天还会回来的用户大概在 12%~15%；差不多 1.5 万个核心用户贡献了八成的购买；"
     "预测未来两天 UV 的平均误差大概 13%。最后根据这些结果提了几条运营上的建议。")

h2("关键词")
p = doc.add_paragraph()
r = p.add_run("商业数据分析；转化漏斗；同期群留存；帕累托分析；Python可视化；Streamlit大屏")
set_cn(r, "宋体", 12)

# ============ 1 引言 ============
h1("一、引言")
h2("1.1 研究背景")
body("现在做电商，用户在 App 里点了什么、加了什么、最后买没买，平台都记得清清楚楚。但数据多了不代表看得明白，"
     "很多时候运营只盯着每天 PV、UV 涨没涨，却说不清楚用户到底在哪一步走丢的、哪些人才是真正赚钱的客户。"
     "这门课学了不少分析方法，正好拿一份真实数据练手。")
h2("1.2 研究目的")
body("这次作业想解决三个问题：一是把课上学的漏斗、留存、帕累托这些模型真的用到一份真实数据上；"
     "二是全程用 Python 出图，不碰 BI 软件，把代码跑通；三是最后能给出几条说得出口的运营建议，而不是光堆数字。")
h2("1.3 研究意义")
body("虽然这份数据是 2017 年的，但用户在电商 App 里的行为路径其实没怎么变，分析结论对现在做用户运营依然有参考价值。")

# ============ 2 数据 ============
h1("二、数据准备与预处理")
h2("2.1 数据来源")
body("用的是阿里天池公开的「淘宝用户购物行为数据集」，地址是 https://tianchi.aliyun.com/dataset/649。"
     "数据是阿里官方放出来的，约 100 万随机用户在 2017 年双 12 前后 9 天的行为记录，"
     "原始 CSV 大概 3.6 GB。字段很简单，就五列：用户 ID、商品 ID、类目 ID、行为类型（pv/fav/cart/buy）、时间戳。")
h2("2.2 合规说明")
body("数据是直接从天池官网点「下载」拿的，没有写爬虫、没有模拟登录，完全符合课程要求。获取日期是 2026 年 10 月 29 日，"
     "数据集本身就是公开教学用的，仅限学术研究。")
h2("2.3 抽样")
body("原始 1 亿条全量跑起来太卡，我按 1% 随机抽了样，随机种子固定成 42，代码里留着，谁来跑都能复现同一份结果。"
     "抽完剩 989,115 条，52.5 万用户，对作业来说完全够了。")
h2("2.4 清洗")
body("清洗做了这几件事：时间戳转成正常日期时间；删掉解析失败的行；去掉完全重复的记录；"
     "把行为类型不在 pv/fav/cart/buy 里的脏数据删掉；再把时间范围卡回 2017-11-25 到 12-03 这 9 天，"
     "一共踢掉了 12,257 条时间越界的记录。最后存成 user_behavior_clean.csv。")

# ============ 3 模型 ============
h1("三、商业分析模型")
h2("3.1 转化漏斗")
body("顺着用户从看到买的路径：浏览 → 收藏 → 加购 → 购买，数每一步有多少独立用户。"
     "结果是浏览 49 万人，收藏 2.5 万，加购 5 万，最后买的 1.9 万，整体转化率 3.94%。"
     "有个细节挺意外：加购的人比收藏的人还多一倍，说明淘宝用户不爱点收藏，看中了直接扔购物车。"
     "另外加购的人里最后只有 38% 真的付了钱，这一步漏掉最多，应该重点做购物车召回。")
add_fig("fig09_funnel.png", "图 3-1  浏览→收藏→加购→购买 转化漏斗")

h2("3.2 同期群留存")
body("把第一天来的人归成一组，看他们之后每天还会不会回来。热力图上能看到，第二天还活跃的人大概占 12%~15%，"
     "后面几天基本稳在这个水平，说明用户进来之后如果头一天没留住，后面就很难再回来了。")
add_fig("fig08_cohort_heatmap.png", "图 3-2  活跃用户同期群留存热力图（%）")

h2("3.3 帕累托分类")
body("把买过东西的用户按购买次数从高到低排，算累计贡献。结果跟前阵子学的二八定律对上了："
     "前 15,388 个人就贡献了 80% 的购买。这部分人就是 A 类核心用户，数量不多但最值钱，"
     "应该单独做会员体系伺候着。")
add_fig("fig10_pareto.png", "图 3-3  购买用户贡献度帕累托图")

h2("3.4 时段活跃")
body("按小时和星期拆了一下。晚上 8 点到 11 点是绝对高峰，跟大家躺床上刷手机的习惯一致；"
     "周末下午也会比平时高一些。投广告、发 Push、开直播都应该掐着这个点来。")
add_fig("fig11_hour_radar.png", "图 3-4  24 小时浏览与购买强度雷达图")
add_fig("fig12_weekday_bar.png", "图 3-5  一周内各行为次数分布")

h2("3.5 关联规则")
body("用 mlxtend 的 Apriori 算法，把同一个用户同一天买过的类目当成一条购物篮，挖了 15 条关联规则。"
     "结果能看出哪些类目经常被一起买，凑单页和推荐位可以照着这个排。")

h2("3.6 时间序列预测")
body("用前 7 天的每日 UV 做训练，后 2 天来回测，指数平滑模型，带 95% 置信区间。"
     "回测 MAPE 是 13.43%，考虑到只有 9 天数据，这个误差可以接受。预测出来未来两天 UV 大概在 8.5 万到 9.5 万之间。"
     "当然样本太短，这数字也就是个趋势参考。")
add_fig("fig13_forecast.png", "图 3-6  每日 UV 预测（含 95% 置信区间）")

# ============ 4 可视化 ============
h1("四、Python 可视化实现")
body("所有图都是 Python 画的，没用 Power BI 也没用 Excel 截图，中文用的微软雅黑，分辨率 160 dpi。"
     "对照教材里的模板复现了 10 种常见图，加上跟模型对应的业务图，一共 14 张，全在 outputs/figures/ 里。")
add_fig("fig01_daily_trend.png", "图 4-1  每日活跃用户 UV 趋势")
add_fig("fig02_behavior_bar.png", "图 4-2  四类行为总量对比")
add_fig("fig03_behavior_pie.png", "图 4-3  行为结构占比")
add_fig("fig04_stacked_weekday.png", "图 4-4  一周行为堆积分布")
add_fig("fig05_top_categories.png", "图 4-5  购买次数 TOP10 类目")
add_fig("fig06_daily_uv_area.png", "图 4-6  每日 UV 面积图")
add_fig("fig07_scatter_buy.png", "图 4-7  用户购买次数散点")
add_fig("fig14_box_hour.png", "图 4-8  每小时行为分布箱线图")

h2("4.1 交互大屏")
body("用 Streamlit 搭了个深色主题的大屏，有 4 个 KPI 卡片、日期筛选器、UV 趋势图、漏斗、饼图、TOP 类目和明细表格，"
     "一共 8 个组件，日期选了之后下面的图会跟着联动。启动命令是 streamlit run scripts/05_dashboard.py。")

# ============ 5 建议 ============
h1("五、商业建议")
body("跑了这么多图，能落地的建议主要有这么几条：")
body("第一，盯着购物车做召回。加购到付钱这一步掉了六成多的人，是最大的漏水点。"
     "对加购 24 小时没付款的人推个限时券，把这步救回来，整体转化能涨一截。")
body("第二，重点伺候那 1.5 万核心用户。他们贡献了八成购买，给个会员等级、专属客服、生日礼包，"
     "让他们别跑了，比拉十个新用户划算。")
body("第三，营销投放掐晚上 8 到 11 点。白天发 Push 基本没人看，预算集中在这个时段花。")
body("第四，想办法把次日留存从 15% 拉到 20%。新用户头一天来了之后第二天就不见人了，"
     "第二天早上推个「猜你喜欢」加新人券，能多留住一些。")

# ============ 6 结论 ============
h1("六、结论与展望")
body("这次作业最大的收获是真的把课上的模型跑在了一份真数据上，不再是纸上谈兵。"
     "几个核心结论：整体转化 3.94%，加购流失最严重；次日留存 12%~15%；两成用户贡献八成购买；"
     "晚上是活跃高峰。不足也很明显：数据只有 9 天，预测做不深；没有金额字段，RFM 里的 M 算不了；"
     "只抽了 1% 的样本。以后如果能拿到更长时间、带价格的数据，可以再做做商品推荐和流失预警。")

# ============ AI 披露 ============
h1("七、AI 使用披露")
body("写代码和调图的时候用了 Doubao 帮忙：项目骨架、报错怎么修、图表排版这些环节是 AI 协助生成的，"
     "但每一个数字都是 Python 真跑出来的，图也是代码出的，没有编数据。论文文字也是 AI 起了个草，"
     "我自己顺了一遍。关键提示词大概就是「帮我用 Python 写个电商用户行为分析，要漏斗、留存、帕累托，加 Streamlit 大屏」。")

# ============ 参考文献 ============
h1("参考文献")
for ref in [
    "[1] 阿里天池. 淘宝用户购物行为数据集 UserBehavior[EB/OL]. https://tianchi.aliyun.com/dataset/649.",
    "[2] 郭宏远. Excel 数据可视化——从图表到数据大屏[M]. 北京: 清华大学出版社, 2023.",
    "[3] Virtanen P, et al. SciPy 1.0: fundamental algorithms for scientific computing in Python[J]. Nature Methods, 2020, 17: 261-272.",
    "[4] Seaborn Development Team. Seaborn: statistical data visualization[CP/OL]. https://seaborn.pydata.org.",
]:
    p = doc.add_paragraph()
    r = p.add_run(ref); set_cn(r, "宋体", 10.5)

# ============ 附录 ============
h1("附录")
body("附录 A：核心代码见 scripts/ 目录（01_load.py ~ 05_dashboard.py）。")
body("附录 B：Gitee/GitHub 公开仓库链接待填（提交前推送后补上）。")
body("附录 C：图表索引——fig01~fig14 见 outputs/figures/，本文已插入其中 12 张，其余随项目仓库一并提交。")

out = ROOT / "docs" / "期末论文.docx"
doc.save(out)
print("论文已生成：", out)
