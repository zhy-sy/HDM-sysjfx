# -*- coding: utf-8 -*-
"""扫描 outputs/ 与 charts/，生成图册 gallery.html。

用法：
    python tools/make_gallery.py
"""
from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
CHARTS = ROOT / "charts"

TPL = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Excel 数据可视化 · 30 张图 Python 复刻图册</title>
<style>
  :root {{
    --bg: #14183a;
    --card: #1c2150;
    --line: #2c3168;
    --text: #eef1ff;
    --sub: #9aa4d2;
    --cyan: #00b0f0;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 48px 28px 72px;
    background: radial-gradient(1200px 600px at 20% -10%, #232a63 0%, var(--bg) 55%);
    color: var(--text);
    font-family: "Microsoft YaHei", "PingFang SC", "Noto Sans SC", system-ui, sans-serif;
  }}
  header {{ max-width: 1180px; margin: 0 auto 40px; }}
  h1 {{ font-size: 30px; margin: 0 0 12px; letter-spacing: .5px; }}
  .sub {{ color: var(--sub); font-size: 15px; line-height: 1.8; margin: 0; }}
  .sub code {{ color: var(--cyan); background: rgba(0,176,240,.10); padding: 2px 6px; border-radius: 4px; }}
  .grid {{
    max-width: 1180px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
    gap: 22px;
  }}
  figure {{
    margin: 0;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 12px;
    overflow: hidden;
    transition: transform .18s ease, border-color .18s ease;
  }}
  figure:hover {{ transform: translateY(-3px); border-color: var(--cyan); }}
  figure img {{ display: block; width: 100%; height: auto; }}
  figcaption {{ padding: 12px 14px 14px; }}
  .idx {{ color: var(--cyan); font-size: 12px; letter-spacing: 1px; }}
  .name {{ font-size: 15px; margin: 3px 0 4px; }}
  .file {{ color: var(--sub); font-size: 12px; font-family: Consolas, Menlo, monospace; }}
  footer {{ max-width: 1180px; margin: 44px auto 0; color: var(--sub); font-size: 13px; }}
</style>
</head>
<body>
<header>
  <h1>Excel 数据可视化 · 30 张图表 Python 复刻</h1>
  <p class="sub">
    数据源：《Excel 数据可视化——从图表到数据大屏》（清华大学，郭宏远）第二章工作簿<br>
    实现：纯 matplotlib 手绘，无 Excel 依赖；每个脚本独立运行，<code>python run_all.py</code> 一键出全部 30 张图
  </p>
</header>
<div class="grid">
{cards}
</div>
<footer>共 {count} 张图 · 统一 1350×945（10:7）深色版式 · 代码见仓库 charts/ 目录</footer>
</body>
</html>
"""

CARD = """  <figure>
    <img src="outputs/{png}" alt="{name}" loading="lazy">
    <figcaption>
      <div class="idx">NO.{idx}</div>
      <div class="name">{name}</div>
      <div class="file">{script}</div>
    </figcaption>
  </figure>"""


def main() -> None:
    pngs = sorted(OUT.glob("*.png"))
    scripts = {p.name.split("_")[0]: p.name for p in sorted(CHARTS.glob("chart*.py"))}
    cards = []
    for p in pngs:
        idx = p.stem.split("_")[0]
        name = p.stem.split("_", 1)[1] if "_" in p.stem else p.stem
        cards.append(
            CARD.format(png=p.name, name=name, idx=idx, script=scripts.get(f"chart{idx}", ""))
        )
    html = TPL.format(cards="\n".join(cards), count=len(pngs))
    target = ROOT / "gallery.html"
    target.write_text(html, encoding="utf-8")
    print(f"已生成：{target}（{len(pngs)} 张图）")


if __name__ == "__main__":
    main()
