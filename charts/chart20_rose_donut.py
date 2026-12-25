# -*- coding: utf-8 -*-
"""图 20　南丁格尔圆环图（对应教材「20 南丁格尔圆环图」）

要点：把饼图的每个扇区复制成多条同心圆环（教材用「占位1~4」系列实现），
环与环之间留极细缝隙，形成放射状的「玫瑰圆环」。

运行： python charts/chart20_rose_donut.py
输出： outputs/20_南丁格尔圆环图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from matplotlib.patches import Wedge

from common.chart_style import (
    BG,
    MUTED,
    RED,
    SUBTEXT,
    TEAL,
    TEXT,
    YELLOW,
    circular_axes,
    mix,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「20 南丁格尔圆环图」B2:G6）
GROUPS = ["[20,30)", "[30,40)", "[40,50)", ">=50"]
SHARE = [0.375, 0.291667, 0.208333, 0.125]
BASE = ["#5A3FD0", "#4A6CE0", "#2FA9C9", YELLOW]

RINGS = 4
R_OUT = 1.0
WIDTH = 0.185
GAP = 0.008


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = circular_axes(fig, [0.245, 0.045, 0.51, 0.66], pad=1.72)

    for k in range(RINGS):
        r_out = R_OUT - k * (WIDTH + GAP)
        start = 90.0
        for s, color in zip(SHARE, BASE):
            sweep = s * 360
            shade = mix(color, "#FFFFFF", 0.08 * k)
            ax.add_patch(Wedge((0, 0), r_out, start - sweep, start, width=WIDTH,
                               facecolor=shade, edgecolor=BG, linewidth=0.8, zorder=3))
            start -= sweep

    start = 90.0
    for name, s, color in zip(GROUPS, SHARE, BASE):
        sweep = s * 360
        mid = np.deg2rad(start - sweep / 2)
        x0, y0 = 1.03 * np.cos(mid), 1.03 * np.sin(mid)
        x1, y1 = 1.20 * np.cos(mid), 1.20 * np.sin(mid)
        x2 = 1.50 if np.cos(mid) >= 0 else -1.50
        ax.plot([x0, x1, x2], [y0, y1, y1], color=color, lw=0.9, zorder=4)
        ax.scatter([x0], [y0], s=22, color=color, zorder=5)
        ax.text(x2 + (0.04 if np.cos(mid) >= 0 else -0.04), y1 + 0.035, name,
                ha="left" if np.cos(mid) >= 0 else "right", va="bottom",
                fontsize=9.2, color=MUTED)
        ax.text(x2 + (0.04 if np.cos(mid) >= 0 else -0.04), y1 - 0.035, pct(s, 1),
                ha="left" if np.cos(mid) >= 0 else "right", va="top",
                fontsize=9.2, color=TEXT)
        start -= sweep

    titles(
        fig,
        "2022年上半年各年龄段人数分布",
        "公司平均年龄32.5，20-30员工比例最高占比37.5%",
        "*注：数据来源于公司人力资源系统，统计日期截至2022.06.30",
    )
    return save(fig, "20_南丁格尔圆环图")


if __name__ == "__main__":
    print("已生成：", main())
