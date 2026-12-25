# -*- coding: utf-8 -*-
"""图 21　南丁格尔玫瑰图（对应教材「20 南丁格尔（PPT）」）

要点：每个扇区角度相同，半径与数值成正比——这才是严格意义的玫瑰图，
适合 6 个以内的类目比较，视觉上比饼图更强调「大小差」。

运行： python charts/chart21_rose_chart.py
输出： outputs/21_南丁格尔玫瑰图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from matplotlib.patches import Wedge

from common.chart_style import (
    BLUE,
    MUTED,
    RED,
    TEXT,
    YELLOW,
    circular_axes,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「20 南丁格尔（PPT）」B2:C8）
DEPTS = ["销售部", "采购部", "工程部", "财务部", "行政部", "人力部"]
SHARE = [0.292, 0.227, 0.175, 0.136, 0.103, 0.05]
COLORS = [RED, YELLOW, "#11A7AD", BLUE, "#37A2DA", "#7A3FB8"]

R_MIN, R_MAX = 0.34, 1.0
GAP_DEG = 1.2


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = circular_axes(fig, [0.245, 0.045, 0.51, 0.66], pad=1.66)

    n = len(DEPTS)
    step = 360.0 / n
    top = max(SHARE)
    for i, (name, s, color) in enumerate(zip(DEPTS, SHARE, COLORS)):
        start = 90 - i * step - GAP_DEG / 2
        sweep = step - GAP_DEG
        r = R_MIN + (R_MAX - R_MIN) * (s / top)
        ax.add_patch(Wedge((0, 0), r, start - sweep, start, facecolor=color,
                           edgecolor="none", zorder=3))
        mid = np.deg2rad(start - sweep / 2)
        ax.text((r + 0.09) * np.cos(mid), (r + 0.09) * np.sin(mid),
                f"{name}\n{pct(s, 1)}", ha="center", va="center",
                fontsize=9.0, color=TEXT, linespacing=1.5)

    titles(
        fig,
        "2021年各部门人数分布（玫瑰图）",
        "销售部占比29.2%最高，人力部5.0%最低",
        "*注：数据来源于公司人力资源系统，统计日期截至2022.01.01",
    )
    return save(fig, "21_南丁格尔玫瑰图")


if __name__ == "__main__":
    print("已生成：", main())
