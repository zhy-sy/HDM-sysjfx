# -*- coding: utf-8 -*-
"""图 17　玉玦图（对应教材「17 玉玦图」）

要点：若干个同心圆弧，每条弧从 12 点方向顺时针展开，长度=该年龄段的占比，
外围一圈深色轨道做「底」，形成层层嵌套的「玉玦」造型。

运行： python charts/chart17_jade_ring.py
输出： outputs/17_玉玦图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    MUTED,
    RED,
    SUBTEXT,
    TEAL,
    TEXT,
    YELLOW,
    circular_axes,
    new_figure,
    pct,
    radial_arc,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「17 玉玦图」B2:D6）
GROUPS = ["[20,30)", "[30,40)", "[40,50)", ">=50"]
SHARE = [0.375, 0.291667, 0.208333, 0.125]
COLORS = [RED, YELLOW, TEAL, "#2F86C8"]

R_OUT = 1.0          # 最外圈半径
WIDTH = 0.185        # 每圈宽度
GAP = 0.022          # 圈间缝隙


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = circular_axes(fig, [0.30, 0.06, 0.46, 0.66], pad=1.22)

    for i, (share, color) in enumerate(zip(SHARE, COLORS)):
        r_out = R_OUT - i * (WIDTH + GAP)
        r_in = r_out - WIDTH
        # 深色轨道
        radial_arc(ax, r_in, r_out, 0, 360, "#242B52", zorder=2)
        # 数据弧：12 点方向顺时针
        sweep = share * 360
        radial_arc(ax, r_in, r_out, 90 - sweep, sweep, color, zorder=3)

        # 圆弧末端外侧标注占比
        ang = np.deg2rad(90 - sweep)
        lx, ly = (r_out + 0.045) * np.cos(ang), (r_out + 0.045) * np.sin(ang)
        ax.text(lx, ly, pct(share, 1), ha="left" if np.cos(ang) >= 0 else "right",
                va="center", fontsize=9.5, color=TEXT)

        # 组别名称：贴在弧起点（12 点方向）左侧
        ax.text(-0.055, r_out - WIDTH * 0.45, GROUPS[i], ha="right", va="center",
                fontsize=9.5, color=color)

    titles(
        fig,
        "2022年上半年年龄分布",
        "公司平均年龄32.5，23-30员工比例最高",
        "*注：数据来源于公司人力资源系统，统计日期截至2022.06.30",
    )
    return save(fig, "17_玉玦图")


if __name__ == "__main__":
    print("已生成：", main())
