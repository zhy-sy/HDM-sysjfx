# -*- coding: utf-8 -*-
"""图 19　南丁格尔圆饼图（对应教材「19 南丁格尔圆饼图」）

要点：等半径饼图，圆心角按人数占比分配，外部用「折线引导 + 标签」
标注部门与占比，避免标签压在扇区上。

运行： python charts/chart19_rose_pie.py
输出： outputs/19_南丁格尔圆饼图.png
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
    SUBTEXT,
    TEAL,
    TEXT,
    YELLOW,
    circular_axes,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「19 南丁格尔圆饼图」B2:C8）
DEPTS = ["销售部", "采购部", "工程部", "财务部", "行政部", "人力部"]
SHARE = [0.292, 0.227, 0.175, 0.136, 0.103, 0.067]
COLORS = [RED, YELLOW, TEAL, BLUE, "#37A2DA", "#7A3FB8"]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = circular_axes(fig, [0.235, 0.045, 0.53, 0.66], pad=1.72)

    start = 90.0
    for name, s, color in zip(DEPTS, SHARE, COLORS):
        sweep = s * 360
        ax.add_patch(Wedge((0, 0), 1.0, start - sweep, start, facecolor=color,
                           edgecolor="none", zorder=3))
        # 引导线：扇区中点 -> 拐点 -> 横线
        mid = np.deg2rad(start - sweep / 2)
        x0, y0 = 1.02 * np.cos(mid), 1.02 * np.sin(mid)
        x1, y1 = 1.22 * np.cos(mid), 1.22 * np.sin(mid)
        x2 = 1.52 if np.cos(mid) >= 0 else -1.52
        ax.plot([x0, x1, x2], [y0, y1, y1], color=color, lw=0.9, zorder=4)
        ax.scatter([x0], [y0], s=22, color=color, zorder=5)
        ax.text(x2 + (0.04 if np.cos(mid) >= 0 else -0.04), y1, f"{name} {pct(s, 1)}",
                ha="left" if np.cos(mid) >= 0 else "right", va="center",
                fontsize=9.5, color=TEXT)
        start -= sweep

    titles(
        fig,
        "2021年各部门人数分布",
        "公司总人数1664，销售部人数最多451，占比29.2%",
        "*注：数据来源于公司人力资源系统，统计日期截至2022.01.01",
    )
    return save(fig, "19_南丁格尔圆饼图")


if __name__ == "__main__":
    print("已生成：", main())
