# -*- coding: utf-8 -*-
"""图 15　水球图（对应教材「15 水球图」）

要点：圆形「水球」内水位高度=完成率，外面套两圈细环，
中间放大百分比，比圆环图更有「进度条」的直觉感。

运行： python charts/chart15_water_ball.py
输出： outputs/15_水球图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from matplotlib.patches import Circle

from common.chart_style import (
    BG,
    BLUE,
    CYAN,
    TEXT,
    circular_axes,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「15 水球图」B2:C3）
RATE = 0.65
R = 1.0


def main() -> pathlib.Path:
    fig = new_figure(6.4, 6.3)
    ax = circular_axes(fig, [0.10, 0.02, 0.80, 0.80], pad=1.15)
    ax.set_ylim(-1.12, 1.12)

    # 装饰环
    ax.add_patch(Circle((0, 0), R * 1.06, facecolor="none", edgecolor=CYAN, lw=1.2, alpha=0.85))
    ax.add_patch(Circle((0, 0), R * 0.97, facecolor="none", edgecolor=CYAN, lw=1.2, alpha=0.85))

    # 水体：以球体为裁剪区
    ball = Circle((0, 0), R, facecolor=BG, edgecolor=BLUE, lw=1.6, zorder=2)
    ax.add_patch(ball)
    level = -R + 2 * R * RATE
    water = ax.fill_between([-R, R], [-R, -R], [level, level], color=BLUE, zorder=3)
    water.set_clip_path(ball)

    ax.text(0, 0.02, pct(RATE, 0), ha="center", va="center", fontsize=44, color=TEXT)

    fig.text(0.5, 0.965, "2022年上半年目标完成率", fontsize=16, fontweight="bold",
             color=TEXT, ha="center", va="top")
    fig.text(0.5, 0.915, "截至6月30日销售目标总体完成率达到65%", fontsize=10,
             color="#C9CBE0", ha="center", va="top")
    return save(fig, "15_水球图")


if __name__ == "__main__":
    print("已生成：", main())
