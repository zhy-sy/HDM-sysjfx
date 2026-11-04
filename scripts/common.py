# -*- coding: utf-8 -*-
"""
公共配置：路径、中文字体、目录自动创建。
所有脚本都从这里 import，避免重复代码。
"""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib

# ---------- 路径 ----------
# scripts/ 的上一级就是项目根目录
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_CLEAN = PROJECT_ROOT / "data" / "clean"
FIG_DIR = PROJECT_ROOT / "outputs" / "figures"
TAB_DIR = PROJECT_ROOT / "outputs" / "tables"

for p in (DATA_RAW, DATA_CLEAN, FIG_DIR, TAB_DIR):
    p.mkdir(parents=True, exist_ok=True)

# 原始数据文件名（用户从天池下载后放进 data/raw/）
RAW_CSV = DATA_RAW / "UserBehavior.csv"
CLEAN_PARQUET = DATA_CLEAN / "user_behavior_clean.csv"

# 原始 CSV 没有表头，手动指定列名
RAW_COLUMNS = ["user_id", "item_id", "category_id", "behavior_type", "timestamp"]

# behavior_type 取值映射
BEHAVIOR_LABELS = {"pv": "浏览", "fav": "收藏", "cart": "加购", "buy": "购买"}

# ---------- 中文字体（Windows） ----------
def setup_chinese_font():
    """让 matplotlib 中文正常显示，负号正常。"""
    matplotlib.rcParams["font.sans-serif"] = [
        "Microsoft YaHei", "SimHei", "PingFang SC", "DejaVu Sans"
    ]
    matplotlib.rcParams["axes.unicode_minus"] = False
    matplotlib.rcParams["figure.dpi"] = 120
    matplotlib.rcParams["savefig.dpi"] = 160   # 论文要求 ≥150dpi

setup_chinese_font()

# 统一配色（业务风，蓝色系）
COLORS = {
    "pv": "#4C78A8",
    "fav": "#72B7B2",
    "cart": "#F58518",
    "buy": "#E45756",
    "main": "#2E5A88",
    "accent": "#E45756",
    "grid": "#DDDDDD",
}
