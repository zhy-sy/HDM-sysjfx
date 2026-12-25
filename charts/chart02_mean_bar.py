# -*- coding: utf-8 -*-
"""图 02　带均值柱形图（对应教材「2 带均值柱形图」）

要点：在渐变柱形图上叠加一条黄色虚线均值参考线，
右侧标注「平均值：2656」，用于快速判断高于/低于均值的区域。

运行： python charts/chart02_mean_bar.py
输出： outputs/02_带均值柱形图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BLUE,
    CYAN,
    GOLD,
    SUBTEXT,
    TEXT,
    clean_axes,
    gradient_bar,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「2 带均值柱形图」B2:D8）
REGION = ["华北", "华南", "东北", "西北", "西南", "华东"]
SALES = [2354, 1902, 3524, 2698, 2896, 2563]
MEAN = sum(SALES) / len(SALES)          # = 2656.17，等价于原表 D 列 AVERAGE 公式


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.075, 0.145, 0.865, 0.60])
    ax.set_xlim(-0.6, len(REGION) + 0.55)
    ax.set_ylim(0, 4000)

    x = np.arange(len(REGION))
    for xi, v in zip(x, SALES):
        gradient_bar(ax, xi, v, 0.30, BLUE, CYAN)
        ax.text(xi, v + 110, f"{v}", ha="center", va="bottom", fontsize=9.5, color=TEXT)

    # 均值参考线：只画到最后一根柱子右侧一点点
    ax.plot([-0.45, len(REGION) - 0.55], [MEAN, MEAN], color=GOLD, lw=2.0,
            linestyle=(0, (6, 4)), zorder=6, solid_capstyle="butt")
    ax.text(len(REGION) - 0.42, MEAN + 130, f"平均值：{MEAN:.0f}", ha="left", va="bottom",
            fontsize=10.5, color=GOLD, clip_on=False)

    ax.set_yticks([])                      # 原图不显示纵轴刻度，只保留基线
    ax.set_xticks(x)
    ax.set_xticklabels(REGION, fontsize=11.5, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=12)

    titles(
        fig,
        "3月各区域销量分布",
        "东北销量最多占比总销量的22%，华南销量最低",
        "*注：数据来源于公司销售系统，统计日期截至2022.03.31",
    )
    return save(fig, "02_带均值柱形图")


if __name__ == "__main__":
    print("已生成：", main())
