# -*- coding: utf-8 -*-
"""图 07　蝴蝶图（百分比版，对应教材「7 蝴蝶图」）

教材这里用 REPT("|", 占比*200) 拼出条形。Python 版直接用水平条形还原，
左右分别代表 2022 年与 2021 年的占比，中轴标注区域名称。

运行： python charts/chart07_butterfly_pct.py
输出： outputs/07_蝴蝶图(百分比).png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BLUE,
    RED,
    SUBTEXT,
    TEXT,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「7 蝴蝶图」B2:D7）
REGION = ["华东", "西北", "东北", "华北", "华南"]
R2022 = [0.36, 0.31, 0.18, 0.13, 0.09]
R2021 = [0.42, 0.26, 0.19, 0.12, 0.05]

GAP = 0.055
BAR_H = 0.36


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.06, 0.14, 0.88, 0.64])
    ax.axis("off")
    ax.set_xlim(-0.62, 0.62)
    ax.set_ylim(len(REGION) - 0.3, -1.0)

    y = np.arange(len(REGION))
    for yi, a, b in zip(y, R2022, R2021):
        ax.barh(yi, -a, left=-GAP, height=BAR_H, color=BLUE, zorder=3)
        ax.text(-GAP - a + 0.012, yi, pct(a), ha="left", va="center", fontsize=9.5, color=TEXT)

        ax.barh(yi, b, left=GAP, height=BAR_H, color=RED, zorder=3)
        ax.text(GAP + b - 0.012, yi, pct(b), ha="right", va="center", fontsize=9.5, color=TEXT)

        ax.text(0, yi, REGION[yi], ha="center", va="center", fontsize=11, color=SUBTEXT)

    ax.text(-0.26, -0.78, "2022年", ha="center", va="center", fontsize=11, color="#37A2DA")
    ax.text(0.26, -0.78, "2021年", ha="center", va="center", fontsize=11, color=RED)

    titles(
        fig,
        "2022年上半年各区域销量占比对比",
        "华东占比最高36%，华南最低9%；2021年华东占比42%，华南仅5%",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "07_蝴蝶图(百分比)")


if __name__ == "__main__":
    print("已生成：", main())
