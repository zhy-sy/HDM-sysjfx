# -*- coding: utf-8 -*-
"""图 14　单值圆环图（对应教材「14 单值圆环图」）

要点：用一段渐变色圆弧（紫 → 粉）表示完成率，剩余部分用深灰补齐，
圆心放大字号百分比 + 说明文字，适合做「单指标」KPI 展示。

运行： python charts/chart14_donut.py
输出： outputs/14_单值圆环图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from matplotlib.patches import Wedge

from common.chart_style import (
    MUTED,
    PURPLE,
    SUBTEXT,
    TEXT,
    circular_axes,
    gradient_ring,
    new_figure,
    pct,
    save,
    titles,
)
from matplotlib.patches import Wedge

# ------------------------------------------------------------------ 数据（源：工作表「14 单值圆环图」B2:C3）
RATE = 0.85
PURPLE_END = "#8A2BA8"     # 圆弧渐变起点
PINK_END = "#F0536E"       # 圆弧渐变终点
R_OUT, WIDTH = 1.0, 0.185


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = circular_axes(fig, [0.285, 0.075, 0.43, 0.615], pad=1.18)

    # 剩余部分（深灰底环）
    ax.add_patch(Wedge((0, 0), R_OUT, 90 - 360 * RATE, 90,
                       width=WIDTH, facecolor="#2B3052", edgecolor="none", zorder=2))

    # 完成部分：整段圆弧做「粉 → 紫」的角度渐变
    sweep = 360 * RATE
    gradient_ring(ax, R_OUT, WIDTH, start_deg=90 - sweep, sweep_deg=sweep,
                  c0=PURPLE_END, c1=PINK_END, zorder=3)

    ax.text(0, 0.02, pct(RATE, 0), ha="center", va="center", fontsize=46,
            color=TEXT, fontweight="normal")
    ax.text(0, -0.30, "目标完成率", ha="center", va="center", fontsize=12.5, color=SUBTEXT)

    titles(
        fig,
        "2022年上半年目标完成率",
        "截至6月30日销售目标总体完成率达到85%",
        "*注：数据来源于公司销售系统",
    )
    return save(fig, "14_单值圆环图")


if __name__ == "__main__":
    print("已生成：", main())
