# -*- coding: utf-8 -*-
"""图 18　跑道图（对应教材「18 跑道图」）

要点：一个部门一条同心「跑道」，每条跑道从 12 点方向顺时针铺开，
长度=该部门人数（相对最大值），配合左侧「部门 + 人数」标签，
既看排名也看相对规模。

运行： python charts/chart18_track.py
输出： outputs/18_跑道图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from common.chart_style import (
    LIGHT_BLUE,
    MUTED,
    RED,
    SUBTEXT,
    TEAL,
    TEXT,
    YELLOW,
    circular_axes,
    new_figure,
    radial_arc,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「18 跑道图」B2:D8）
DEPTS = ["销售部", "采购部", "工程部", "财务部", "行政部", "人力部"]
HEADS = [451, 326, 293, 238, 226, 130]
COLORS = [RED, YELLOW, TEAL, LIGHT_BLUE, "#2F86C8", "#7A3FB8"]

R_OUT = 1.0
WIDTH = 0.135
GAP = 0.018
FULL_SWEEP = 300.0        # 人数最多的部门扫过 300°，其余按比例


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = circular_axes(fig, [0.33, 0.055, 0.44, 0.64], pad=1.24)

    top = max(HEADS)
    for i, (name, n, color) in enumerate(zip(DEPTS, HEADS, COLORS)):
        r_out = R_OUT - i * (WIDTH + GAP)
        r_in = r_out - WIDTH
        radial_arc(ax, r_in, r_out, 0, 360, "#242B52", zorder=2)
        sweep = n / top * FULL_SWEEP
        radial_arc(ax, r_in, r_out, 90 - sweep, sweep, color, zorder=3)
        # 左侧标签：部门 + 人数
        ax.text(-0.055, (r_in + r_out) / 2, f"{name} {n}", ha="right", va="center",
                fontsize=9.2, color=SUBTEXT)

    titles(
        fig,
        "2022年上半年各部门人数",
        "公司总人数1664，销售部人数最多451，占比27%",
        "*注：数据来源于公司人力资源系统，统计日期截至2022.06.30",
    )
    return save(fig, "18_跑道图")


if __name__ == "__main__":
    print("已生成：", main())
