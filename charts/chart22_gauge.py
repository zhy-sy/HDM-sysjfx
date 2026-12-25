# -*- coding: utf-8 -*-
"""图 22　仪表盘图（对应教材「22 仪表盘图」）

要点：以 50~150 为刻度、每 10 个单位占 2.7°（合计 270°）的圆形仪表，
外圈粗蓝环 + 内侧分段色带（青 / 黄 / 红），白色指针指向当前值 76，
中心显示读数。角度换算与教材 F3=70.2 的算法一致。

运行： python charts/chart22_gauge.py
输出： outputs/22_仪表盘图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from matplotlib.patches import Circle, Wedge

from common.chart_style import (
    BLUE,
    BG,
    GOLD,
    MUTED,
    RED,
    SUBTEXT,
    TEAL,
    TEXT,
    circular_axes,
    new_figure,
    save,
)

# ------------------------------------------------------------------ 数据（源：工作表「22 仪表盘图」B2:H5）
VALUE = 76
V_MIN, V_MAX, STEP = 50, 150, 10
START_ANGLE = 225.0
DEG_PER_UNIT = 2.7


def angle_of(v: float) -> float:
    """把刻度值换算成角度（从 50 起顺时针）。"""
    return START_ANGLE - (v - V_MIN) * DEG_PER_UNIT


def color_of(v: float) -> str:
    if v < 80:
        return TEAL
    if v < 120:
        return GOLD
    return RED


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = circular_axes(fig, [0.27, 0.03, 0.46, 0.68], pad=1.32)

    # 外圈粗蓝环
    ax.add_patch(Wedge((0, 0), 1.0, angle_of(V_MAX), START_ANGLE, width=0.085,
                       facecolor=BLUE, edgecolor="none", zorder=2))

    # 内侧分段色带（每 10 个单位一段，段间留缝）
    for v in range(V_MIN, V_MAX, STEP):
        a_hi, a_lo = angle_of(v), angle_of(v + STEP)      # a_lo < a_hi
        ax.add_patch(Wedge((0, 0), 0.895, a_lo, a_hi, width=0.095,
                           facecolor=color_of(v), edgecolor=BG, linewidth=1.4, zorder=3))
        mid = np.deg2rad((a_lo + a_hi) / 2)
        ax.text(0.975 * np.cos(mid), 0.975 * np.sin(mid), f"{v}", ha="center", va="center",
                fontsize=8.8, color=TEXT, zorder=4)

    # 指针
    a = np.deg2rad(angle_of(VALUE))
    ax.plot([0, 0.62 * np.cos(a)], [0, 0.62 * np.sin(a)], color=TEXT, lw=1.6, zorder=6)
    ax.add_patch(Circle((0, 0), 0.035, facecolor=TEXT, edgecolor="none", zorder=7))

    ax.text(0, -0.36, f"{VALUE}", ha="center", va="center", fontsize=30, color=TEXT)

    fig.text(0.5, 0.955, "2022年6月29日公司整体运营指数良好", fontsize=16.5,
             fontweight="bold", color=TEXT, ha="center", va="top")
    fig.text(0.5, 0.022, "*注：指数区间 50~150，指针读数为 76，处于「良好」区间",
             fontsize=8.2, color=MUTED, ha="center", va="bottom")
    return save(fig, "22_仪表盘图")


if __name__ == "__main__":
    print("已生成：", main())
