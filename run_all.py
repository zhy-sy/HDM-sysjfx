# -*- coding: utf-8 -*-
"""一键运行 charts/ 下的全部图表脚本。

用法：
    python run_all.py

每个脚本也可单独运行，例如：
    python charts/chart01_gradient_bar.py
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
CHART_DIR = ROOT / "charts"


def main() -> int:
    scripts = sorted(CHART_DIR.glob("chart*.py"))
    if not scripts:
        print("charts/ 目录下没有找到 chart*.py")
        return 1

    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    env["MPLBACKEND"] = "Agg"

    ok = 0
    failed: list[str] = []
    t0 = time.time()

    for i, sp in enumerate(scripts, 1):
        print(f"[{i:02d}/{len(scripts)}] {sp.name} ... ", end="", flush=True)
        res = subprocess.run(
            [sys.executable, str(sp)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
        )
        if res.returncode == 0:
            ok += 1
            print("OK")
        else:
            failed.append(sp.name)
            print("FAILED")
            tail = (res.stdout or "")[-1500:] + (res.stderr or "")[-1500:]
            if tail.strip():
                print(tail)

    print("-" * 62)
    print(f"完成：成功 {ok} / {len(scripts)}，用时 {time.time() - t0:.1f}s")
    if failed:
        print("失败脚本：" + "、".join(failed))
        return 1
    print("全部图片已输出到 outputs/ 目录")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
