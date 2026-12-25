# -*- coding: utf-8 -*-
"""图 04　标注柱形图（对应教材「4 标注柱形图」）

要点：每根柱子一种颜色（同类目固定配色），柱顶用同色「标签块」直接标注数值，
省掉纵轴刻度，让读者一眼读到数据。

运行： python charts/chart04_labeled_bar.py
输出： outputs/04_标注柱形图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    SUBTEXT,
    TEXT,
    chip,
    clean_axes,
    gradient_bar,
    mix,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「4 标注柱形图」B2:C10）
GOODS = ["口红", "面膜", "隔离", "防晒", "精华", "面霜", "眼影", "气垫"]
SALES = [9221, 5102, 6571, 5760, 6321, 8612, 2645, 5321]
COLORS = ["#7BBDD5", "#6FA287", "#E66B4C", "#FFC000",
          "#0097E0", "#0070C0", "#5B54C0", "#4E3FA0"]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.085, 0.145, 0.875, 0.645])
    ax.set_xlim(-0.65, len(GOODS) - 0.35)
    ax.set_ylim(0, 10800)

    x = np.arange(len(GOODS))
    for xi, v, c in zip(x, SALES, COLORS):
        gradient_bar(ax, xi, v, 0.34, mix(c, "#000000", 0.22), c)
        # 标签块：紧贴柱顶，底色比柱体略深，形成「标注」层次
        chip(ax, xi, v + 430, f"{v}", fc=mix(c, "#000000", 0.30), size=9.0, pad=0.30)

    ax.set_yticks([0, 2000, 4000, 6000, 8000, 10000])
    ax.set_yticklabels(["0", "2000", "4000", "6000", "8000", "10000"],
                       fontsize=10, color=SUBTEXT)
    ax.set_xticks(x)
    ax.set_xticklabels(GOODS, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=True, bottom=True)

    titles(
        fig,
        "2021年商品销量情况",
        "口红销量最好达9221，是眼影最低值2645近3.5倍",
        "*注：数据来源于公司销售系统，统计日期截至2022.08.31",
    )
    return save(fig, "04_标注柱形图")


if __name__ == "__main__":
    print("已生成：", main())
