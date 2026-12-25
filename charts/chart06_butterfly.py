# -*- coding: utf-8 -*-
"""图 06　蝴蝶图（对应教材「6 蝴蝶图」）

要点：以区域名为中轴，左侧画 2022 年、右侧画 2021 年的水平条形，
两个年度共用同一刻度，一眼看出增减方向与幅度。

运行： python charts/chart06_butterfly.py
输出： outputs/06_蝴蝶图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BLUE,
    RED,
    SUBTEXT,
    TEXT,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「6 蝴蝶图」B2:F7）
REGION = ["华南", "华北", "东北", "西北", "华东"]
SALES_2022 = [2238, 1531, 1426, 1321, 1215]
SALES_2021 = [2066, 1436, 1531, 1265, 1003]

GAP = 210          # 中轴标签两侧留白
BAR_H = 0.42


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.05, 0.135, 0.90, 0.66])
    ax.axis("off")
    ax.set_xlim(-2900, 2900)
    ax.set_ylim(len(REGION) - 0.35, -1.05)   # 翻转 y 轴，第一行在最上方

    y = np.arange(len(REGION))
    for yi, a, b in zip(y, SALES_2022, SALES_2021):
        # 左侧（2022）：从中轴向左边延伸
        ax.barh(yi, -a, left=-GAP, height=BAR_H, color=BLUE, zorder=3)
        ax.text(-GAP - a + 60, yi, f"{a}", ha="left", va="center", fontsize=9.5, color=TEXT)
        # 右侧（2021）
        ax.barh(yi, b, left=GAP, height=BAR_H, color=RED, zorder=3)
        ax.text(GAP + b - 60, yi, f"{b}", ha="right", va="center", fontsize=9.5, color=TEXT)
        # 中轴区域名
        ax.text(0, yi, REGION[yi], ha="center", va="center", fontsize=11, color=SUBTEXT)

    # 年度表头
    ax.text(-1000, -0.82, "2022", ha="center", va="center", fontsize=11, color="#37A2DA")
    ax.text(1000, -0.82, "2021", ha="center", va="center", fontsize=11, color=RED)

    titles(
        fig,
        "2022年上半年各区域对比去年销量",
        "2022年整体销量高于2021年，只有东北区域较2021有所下降",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "06_蝴蝶图")


if __name__ == "__main__":
    print("已生成：", main())
