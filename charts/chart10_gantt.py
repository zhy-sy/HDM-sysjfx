# -*- coding: utf-8 -*-
"""图 10　甘特图（对应教材「10 甘特图」）

要点：横轴为日期、纵轴为项目阶段，条形长度＝项目天数，
条内标注完成度百分比，顶部每 15 天一条虚线时间刻度。

运行： python charts/chart10_gantt.py
输出： outputs/10_甘特图.png
"""
from __future__ import annotations

import datetime as dt
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BLUE,
    CYAN,
    GRID,
    MUTED,
    SUBTEXT,
    TEXT,
    clean_axes,
    gradient_image,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「10 甘特图」B3:G10）
TASKS = ["制定计划", "方案设计", "资源调配", "第一阶段", "第二阶段", "第三阶段", "项目总结"]
START = [
    dt.date(2022, 3, 1), dt.date(2022, 3, 13), dt.date(2022, 3, 22), dt.date(2022, 4, 2),
    dt.date(2022, 4, 16), dt.date(2022, 5, 11), dt.date(2022, 5, 26),
]
DAYS = [11, 8, 10, 13, 24, 14, 7]
FINISH = [0.51, 0.32, 0.21, 0.85, 0.36, 0.68, 0.68]

ORIGIN = dt.date(2022, 3, 1)


def main() -> pathlib.Path:
    fig = new_figure(9.3, 6.3)
    ax = fig.add_axes([0.155, 0.155, 0.815, 0.575])
    ax.set_xlim(-2, (dt.date(2022, 6, 16) - ORIGIN).days)
    ax.set_ylim(len(TASKS) - 0.35, -1.2)      # 反转 y：第一项在最上面

    # 每 15 天的竖向虚线 + 顶部日期标签
    ticks = [(dt.date(2022, 3, 1) + dt.timedelta(days=15 * i)) for i in range(8)]
    for t in ticks:
        xd = (t - ORIGIN).days
        ax.plot([xd, xd], [-0.5, len(TASKS) - 0.6], color=GRID, lw=0.9,
                linestyle=(0, (5, 5)), zorder=1)
        ax.text(xd, -0.78, f"{t.year}/{t.month}/{t.day}", ha="center", va="center",
                fontsize=9.5, color=SUBTEXT)

    for i, (s, d, f) in enumerate(zip(START, DAYS, FINISH)):
        x0 = (s - ORIGIN).days
        ax.barh(i, d, left=x0, height=0.44, color=BLUE, zorder=3)
        ax.text(x0 + d / 2, i, pct(f, 0), ha="center", va="center", fontsize=9.5,
                color=TEXT, zorder=6)

    ax.set_yticks(np.arange(len(TASKS)))
    ax.set_yticklabels(TASKS, fontsize=11, color=SUBTEXT)
    ax.set_xticks([])
    clean_axes(ax, ygrid=False, bottom=False)
    ax.tick_params(axis="y", pad=12)

    titles(fig, "2022年化妆品类目采购项目进度", title_y=0.955, size=17)
    fig.text(0.5, 0.022, "*注：横轴为计划日期，条内数字为当前完成度",
             fontsize=8.2, color=MUTED, ha="center", va="bottom")
    return save(fig, "10_甘特图")


if __name__ == "__main__":
    print("已生成：", main())
