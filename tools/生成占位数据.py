"""
生成占位数据 —— 只是为了让第 1 周能动手，不是真实观测。

它做的事：造一份格式跟真实台站雪深数据一模一样的 CSV，
20 个站点 × 151 天（2025-11-01 ~ 2026-03-31），冬天的雪深曲线 + 随机噪声 + 少量缺测。

真数据到了之后，这个文件就没用了（但别删，留着当测试用的固定数据）。

只用 Python 自带的库，不需要装任何东西。
运行：python tools/生成占位数据.py
"""

import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(20251207)      # 固定随机种子，每次生成的数据一样，方便对比

HERE = Path(__file__).parent.parent        # 项目根目录
OUT = HERE / "data" / "雪深_占位.csv"
OUT.parent.mkdir(exist_ok=True)

# 青藏高原上真实存在的台站名（数值是编的）
STATIONS = [
    ("55228", "那曲",   31.48, 92.07, 4507),
    ("55229", "安多",   32.35, 91.10, 4800),
    ("55493", "当雄",   30.48, 91.10, 4200),
    ("55312", "聂荣",   32.10, 92.30, 4700),
    ("55316", "索县",   31.88, 93.78, 3900),
    ("55324", "比如",   31.48, 93.68, 3950),
    ("55330", "嘉黎",   30.67, 93.28, 4300),
    ("55225", "班戈",   31.38, 90.02, 4700),
    ("55313", "申扎",   30.93, 88.70, 4670),
    ("55314", "尼玛",   31.78, 87.23, 4530),
    ("55321", "双湖",   33.20, 88.83, 4900),
    ("55572", "日喀则", 29.25, 88.88, 3836),
    ("55664", "江孜",   28.92, 89.60, 4040),
    ("55690", "定日",   28.65, 87.12, 4300),
    ("55680", "帕里",   27.73, 89.08, 4300),
    ("55691", "错那",   27.98, 91.95, 4280),
    ("55696", "隆子",   28.42, 92.47, 3860),
    ("56312", "林芝",   29.65, 94.37, 2993),
    ("56311", "波密",   29.87, 95.77, 2736),
    ("55437", "丁青",   31.42, 95.60, 3873),
]

START = date(2025, 11, 1)
DAYS = 151


def date_of(i):
    """第 i 天的日期。用 datetime 算，不要自己数月份（我第一版就是自己数的，生成了 11-31）。"""
    return (START + timedelta(days=i)).isoformat()


rows = []
for sid, name, lat, lon, elev in STATIONS:
    # 每个站有自己的"雪多雪少"性格：海拔高的更容易积雪
    amplitude = 2 + (elev - 3000) / 120         # 大约 2 ~ 18 cm 的峰值
    for i in range(DAYS):
        # 冬季曲线：中间（1 月）最厚，两头接近 0
        season = math.sin(math.pi * i / (DAYS - 1))
        base = amplitude * season
        noise = random.gauss(0, 1.8)
        depth = max(0.0, base + noise)

        # 偶尔完全没雪（晴天）
        if depth < 2 and random.random() < 0.5:
            depth = 0.0

        # 5% 缺测
        if random.random() < 0.05:
            depth_text = ""
        else:
            depth_text = f"{depth:.1f}"

        rows.append([sid, name, f"{lat:.2f}", f"{lon:.2f}", elev, date_of(i), depth_text])

with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["站号", "站点名", "纬度", "经度", "海拔_m", "日期", "雪深_cm"])
    writer.writerows(rows)

print(f"生成完成：{OUT}")
print(f"一共 {len(rows)} 行，{len(STATIONS)} 个站 × {DAYS} 天")
