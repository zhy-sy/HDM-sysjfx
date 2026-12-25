# -*- coding: utf-8 -*-
"""图 16　波浪水球图（对应教材「16 波浪水球图」）

要点：在图 15 的平坦水位上叠加两条正弦波，形成流动感；
波形用两个相位差 1/3 周期的正弦曲线叠出来，水球外仍套装饰环。

运行： python charts/chart16_wave_ball.py
输出： outputs/16_波浪水球图.png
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
)

# ------------------------------------------------------------------ 数据（源：工作表「16 波浪水球图 」B3:C4）
RATE = 0.65
R = 1.0
AMP = 0.085
PERIODS = 2.0


def main() -> pathlib.Path:
    fig = new_figure(6.4, 6.3)
    ax = circular_axes(fig, [0.10, 0.02, 0.80, 0.80], pad=1.15)
    ax.set_ylim(-1.12, 1.12)

    ax.add_patch(Circle((0, 0), R * 1.06, facecolor="none", edgecolor=CYAN, lw=1.2, alpha=0.9))
    ball = Circle((0, 0), R, facecolor=BG, edgecolor=CYAN, lw=1.2, zorder=2)
    ax.add_patch(ball)

    level = -R + 2 * R * RATE
    xs = np.linspace(-R, R, 600)
    k = PERIODS * 2 * np.pi / (2 * R)

    # 后层波形（略深、相位偏移），再叠前层亮波
    back = level + AMP * np.sin(k * xs[None, :] + np.array([[0.0], [2.1]]))
    back_y = back.max(axis=0)
    ax.fill_between(xs, -R, back_y, color=BLUE, alpha=0.55, zorder=3).set_clip_path(ball)

    front = level + AMP * 1.15 * np.sin(k * xs + np.pi / 2.0)
    ax.fill_between(xs, -R, front, color=BLUE, zorder=4).set_clip_path(ball)
    line = ax.plot(xs, front, color="#33B4F0", lw=1.0, zorder=5)[0]
    line.set_clip_path(ball)

    ax.text(0, 0.06, pct(RATE, 0), ha="center", va="center", fontsize=42, color=TEXT)

    fig.text(0.5, 0.965, "2022年上半年目标完成率", fontsize=16, fontweight="bold",
             color=TEXT, ha="center", va="top")
    fig.text(0.5, 0.915, "截至6月30日销售目标总体完成率达到65%", fontsize=10,
             color="#C9CBE0", ha="center", va="top")
    return save(fig, "16_波浪水球图")


if __name__ == "__main__":
    print("已生成：", main())
