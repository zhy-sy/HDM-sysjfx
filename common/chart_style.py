# -*- coding: utf-8 -*-
"""第二章 30 张图表的公共样式与绘图工具。

所有图表脚本都从本模块取配色、标题版式和绘图辅助函数，
以保证 30 张图在视觉上属于同一套「深色商务风」模板。
"""
from __future__ import annotations

import pathlib

import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.patches import Circle, Polygon, Rectangle, Wedge

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "outputs"

# ---------------------------------------------------------------- 配色（取自原 Excel 图表）
BG = "#1A1E43"          # 画布底色
CARD = "#232A55"        # 卡片 / 标注底色
BLUE = "#0070C0"        # 主蓝
CYAN = "#00B0F0"        # 渐变亮端
LIGHT_BLUE = "#82ADD7"  # 次级蓝
PALE_BLUE = "#A9D2EC"   # 浅蓝
DEEP_BLUE = "#17436F"   # 深蓝
RED = "#E74E69"         # 主红
DEEP_RED = "#A93B4A"    # 深红
YELLOW = "#F5C353"      # 主黄
GOLD = "#FFC000"        # 金黄
TEAL = "#11A7AD"        # 青绿
MINT = "#66CBDD"        # 浅青
GREEN = "#6FA287"       # 灰绿
PURPLE = "#7A3FB8"      # 紫
VIOLET = "#4E4BC0"      # 蓝紫
TEXT = "#FFFFFF"
SUBTEXT = "#C9CBE0"
MUTED = "#9FA3BE"
GRID = "#404361"
TRACK = "#7C819B"

FONT_CANDIDATES = [
    "Microsoft YaHei",
    "Microsoft YaHei UI",
    "SimHei",
    "Noto Sans SC",
    "Noto Sans CJK SC",
    "Source Han Sans SC",
    "PingFang SC",
    "WenQuanYi Zen Hei",
    "Arial",
]


def setup_style() -> str:
    """注册中文字体并设置全局 rcParams，返回实际使用的字体名。"""
    from matplotlib import font_manager

    available = {f.name for f in font_manager.fontManager.ttflist}
    family = [f for f in FONT_CANDIDATES if f in available] or ["DejaVu Sans"]
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": family,
            "axes.unicode_minus": False,
            "text.color": TEXT,
            "axes.labelcolor": SUBTEXT,
            "xtick.color": SUBTEXT,
            "ytick.color": SUBTEXT,
            "figure.facecolor": BG,
            "savefig.facecolor": BG,
            "axes.facecolor": BG,
            "figure.dpi": 150,
            "savefig.dpi": 150,
            "text.antialiased": True,
        }
    )
    return family[0]


def new_figure(width: float = 9.0, height: float = 6.3) -> plt.Figure:
    """创建一张深色底图。"""
    setup_style()
    fig = plt.figure(figsize=(width, height), facecolor=BG)
    return fig


def titles(
    fig: plt.Figure,
    title: str,
    subtitle: str = "",
    footnote: str = "",
    title_y: float = 0.945,
    x: float = 0.048,
    size: float = 17.5,
) -> None:
    """标题 + 副标题 + 脚注的固定版式。"""
    fig.text(x, title_y, title, fontsize=size, fontweight="bold", color=TEXT, ha="left", va="top")
    if subtitle:
        fig.text(x, title_y - 0.065, subtitle, fontsize=11.5, color=SUBTEXT, ha="left", va="top")
    if footnote:
        fig.text(x, 0.026, footnote, fontsize=8.2, color=MUTED, ha="left", va="bottom")


def clean_axes(
    ax: plt.Axes,
    xgrid: bool = False,
    ygrid: bool = True,
    left: bool = False,
    bottom: bool = True,
    tick_size: float = 10,
) -> None:
    """去掉边框，只保留需要的虚线网格与刻度样式。"""
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    if bottom:
        ax.spines["bottom"].set_visible(True)
        ax.spines["bottom"].set_color(GRID)
        ax.spines["bottom"].set_linewidth(1.0)
    if left:
        ax.spines["left"].set_visible(True)
        ax.spines["left"].set_color(GRID)
        ax.spines["left"].set_linewidth(1.0)
    ax.grid(
        axis="y" if ygrid and not xgrid else ("x" if xgrid and not ygrid else "both"),
        color=GRID,
        linestyle=(0, (4, 4)),
        linewidth=0.9,
        alpha=0.9,
    )
    if not ygrid and not xgrid:
        ax.grid(False)
    ax.tick_params(axis="both", length=0, labelsize=tick_size, pad=8)


def px_ratio(ax: plt.Axes) -> float:
    """返回「每 x 数据单位像素数 / 每 y 数据单位像素数」，用于画正圆/胶囊。"""
    t = ax.transData
    dx = t.transform((1.0, 0.0))[0] - t.transform((0.0, 0.0))[0]
    dy = t.transform((0.0, 1.0))[1] - t.transform((0.0, 0.0))[1]
    return abs(dx / dy) if dy else 1.0


def gradient_image(
    ax: plt.Axes,
    x0: float,
    x1: float,
    y0: float,
    y1: float,
    c0: str,
    c1: str,
    zorder: float = 3,
) -> plt.AxesImage:
    """画一块竖直渐变色块（下 c0 上 c1），铺满给定数据范围。"""
    grad = np.linspace(0.0, 1.0, 256).reshape(-1, 1)
    cmap = LinearSegmentedColormap.from_list("grad", [c0, c1])
    return ax.imshow(
        grad,
        extent=(x0, x1, y0, y1),
        origin="lower",
        aspect="auto",
        cmap=cmap,
        zorder=zorder,
        interpolation="bilinear",
    )


def capsule_polygon(
    x: float, y0: float, y1: float, w: float, ratio: float
) -> Polygon | None:
    """构造竖直胶囊形（两端半圆）的裁剪多边形。"""
    if y1 <= y0:
        return None
    r = w / 2.0
    ry = r * ratio
    if y1 - y0 <= 2 * ry:  # 太矮就退化成普通矩形
        ry = (y1 - y0) / 2.0
    th = np.linspace(0, np.pi, 48)
    bottom = np.column_stack(
        [x + r * np.cos(th), y0 + ry - ry * np.sin(np.abs(th))]
    )  # 右 -> 左 下半圆
    top = np.column_stack(
        [x - r * np.cos(th), y1 - ry + ry * np.sin(np.abs(th))]
    )  # 左 -> 右 上半圆
    pts = np.vstack([bottom, top])
    return Polygon(pts, closed=True, facecolor="none", edgecolor="none")


def gradient_bar(
    ax: plt.Axes,
    x: float,
    height: float,
    width: float,
    c0: str = BLUE,
    c1: str = CYAN,
    rounded: bool = False,
    zorder: float = 3,
    alpha: float = 1.0,
) -> None:
    """单根渐变色柱：默认直角，rounded=True 时两端半圆。"""
    if height <= 0:
        return
    im = gradient_image(ax, x - width / 2, x + width / 2, 0, height, c0, c1, zorder=zorder)
    im.set_alpha(alpha)
    if rounded:
        patch = capsule_polygon(x, 0.0, height, width, px_ratio(ax))
        if patch is not None:
            ax.add_patch(patch)
            im.set_clip_path(patch)


def gradient_barh(
    ax: plt.Axes,
    y: float,
    length: float,
    height: float,
    c0: str = BLUE,
    c1: str = CYAN,
    zorder: float = 3,
) -> None:
    """水平渐变条（左黑右亮）。"""
    if length <= 0:
        return
    grad = np.linspace(0.0, 1.0, 256).reshape(1, -1)
    cmap = LinearSegmentedColormap.from_list("gradh", [c0, c1])
    ax.imshow(
        grad,
        extent=(0, length, y - height / 2, y + height / 2),
        origin="lower",
        aspect="auto",
        cmap=cmap,
        zorder=zorder,
        interpolation="bilinear",
    )


def chip(
    ax: plt.Axes,
    x: float,
    y: float,
    text: str,
    fc: str = CARD,
    tc: str = TEXT,
    size: float = 8.8,
    pad: float = 0.30,
    ec: str = "none",
    lw: float = 0.9,
    zorder: float = 7,
    ha: str = "center",
    va: str = "center",
    bold: bool = False,
    transform=None,
) -> plt.Text:
    """圆角小标签（数值气泡）。transform 可传 ax.transAxes 做图例。"""
    kwargs = {} if transform is None else {"transform": transform, "clip_on": False}
    return ax.text(
        x,
        y,
        text,
        ha=ha,
        va=va,
        fontsize=size,
        color=tc,
        zorder=zorder,
        fontweight="bold" if bold else "normal",
        bbox=dict(boxstyle=f"round,pad={pad}", fc=fc, ec=ec, lw=lw, alpha=1.0),
        **kwargs,
    )


def dot(ax: plt.Axes, x: float, y: float, size: float = 90, fc: str = TEXT,
        ec: str = BLUE, lw: float = 1.6, zorder: float = 8) -> None:
    """数据点圆珠（scatter 保证是正圆）。"""
    ax.scatter([x], [y], s=size, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)


def smooth_xy(x: np.ndarray, y: np.ndarray, n: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """Catmull-Rom 样条插值，得到平滑折线（不依赖 scipy）。"""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if len(x) < 3:
        return x, y
    xs = np.concatenate([[x[0] + (x[0] - x[1])], x, [x[-1] + (x[-1] - x[-2])]])
    ys = np.concatenate([[y[0] + (y[0] - y[1])], y, [y[-1] + (y[-1] - y[-2])]])
    out_x, out_y = [], []
    for i in range(1, len(xs) - 2):
        p0, p1, p2, p3 = (xs[i - 1], ys[i - 1]), (xs[i], ys[i]), (xs[i + 1], ys[i + 1]), (xs[i + 2], ys[i + 2])
        t = np.linspace(0, 1, max(2, n // (len(x) - 1)), endpoint=False)
        t2, t3 = t ** 2, t ** 3
        out_x.append(0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3))
        out_y.append(0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3))
    out_x.append(np.array([x[-1]]))
    out_y.append(np.array([y[-1]]))
    return np.concatenate(out_x), np.concatenate(out_y)


def radial_arc(
    ax: plt.Axes,
    r_in: float,
    r_out: float,
    start_deg: float,
    sweep_deg: float,
    color: str,
    alpha: float = 1.0,
    zorder: float = 3,
) -> None:
    """在直角坐标系里画一段圆环（用于玉玦图/跑道图）。"""
    if sweep_deg <= 0:
        return
    ax.add_patch(
        Wedge(
            (0, 0),
            r_out,
            start_deg,
            start_deg + sweep_deg,
            width=r_out - r_in,
            facecolor=color,
            edgecolor="none",
            alpha=alpha,
            zorder=zorder,
        )
    )


def circular_axes(fig: plt.Figure, rect: list[float], pad: float = 1.0) -> plt.Axes:
    """等比例、无坐标轴的圆形绘图区。"""
    ax = fig.add_axes(rect)
    ax.set_aspect("equal")
    ax.set_xlim(-pad, pad)
    ax.set_ylim(-pad, pad)
    ax.axis("off")
    ax.set_facecolor(BG)
    return ax


def gradient_ring(
    ax: plt.Axes,
    r_out: float,
    width: float,
    start_deg: float,
    sweep_deg: float,
    c0: str,
    c1: str,
    n: int = 560,
    zorder: float = 3,
) -> None:
    """用 RGBA 贴图绘制「沿角度渐变」的圆环段，避免扇形拼接出现锯齿缝。

    start_deg 为起始角（逆时针为正，0° 指向 +x），sweep_deg 为逆时针扫过的角度，
    角度为负即顺时针展开；颜色由 c0 平滑过渡到 c1。
    """
    r_in = r_out - width
    lim = r_out * 1.03
    xs = np.linspace(-lim, lim, n)
    ys = np.linspace(-lim, lim, n)
    xg, yg = np.meshgrid(xs, ys)
    rr = np.hypot(xg, yg)
    tt = (np.degrees(np.arctan2(yg, xg)) - start_deg) % 360.0
    if sweep_deg < 0:
        tt = (start_deg - np.degrees(np.arctan2(yg, xg))) % 360.0
        sweep = -sweep_deg
    else:
        sweep = sweep_deg
    inside = (rr <= r_out) & (rr >= r_in) & (tt <= sweep)
    t = np.clip(tt / max(sweep, 1e-6), 0.0, 1.0)

    a = np.array(to_rgb(c0))
    b = np.array(to_rgb(c1))
    img = np.zeros((n, n, 4))
    img[..., :3] = a + (b - a) * t[..., None]
    img[..., 3] = inside.astype(float)
    ax.imshow(img, extent=(-lim, lim, -lim, lim), origin="lower", zorder=zorder,
              interpolation="bilinear")


def save(fig: plt.Figure, name: str) -> pathlib.Path:
    """保存到 outputs/ 目录并关闭画布。"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / f"{name}.png"
    fig.savefig(path, dpi=150, facecolor=fig.get_facecolor())
    plt.close(fig)
    return path


def mix(c1: str, c2: str, t: float) -> tuple[float, float, float]:
    """两色线性插值。"""
    a, b = np.array(to_rgb(c1)), np.array(to_rgb(c2))
    return tuple(a + (b - a) * t)


def thousands(v: float) -> str:
    """整数千分位。"""
    return f"{v:,.0f}"


def pct(v: float, digits: int = 1, signed: bool = False) -> str:
    """小数转百分数文本。"""
    if signed:
        return f"{v * 100:+.{digits}f}%"
    return f"{v * 100:.{digits}f}%"
