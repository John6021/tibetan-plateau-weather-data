"""
任务：src/05_清洗.py
输入：data / all_raw.csv（65 万行、16 列） 输出：屏幕上的清洗报告 + data / clean.csv
规矩：不许覆盖 all_raw.csv。 原始数据永远留着，清洗结果另存一个文件——这样出错了能重来。

第 1 步：删掉 5 个 _ATTRIBUTES 列
第 2 步：把 DATE 从字符串转成日期类型
第 3 步：SNWD 从毫米转成厘米
第 4 步：看看有多少极端值（先别删）
第 5 步：保存
"""

from pathlib import Path
import pandas as pd

# // 为了保证原csv文件all_raw.csv的完整性，不能修改里面的任何内容
IN = Path(__file__).parent.parent / 'data' / 'all_raw.csv'
OUT = Path(__file__).parent.parent / 'data' / 'clean.csv'

df = pd.read_csv(IN)
del_cols = sorted(col for col in df.columns if col.endswith('_ATTRIBUTES'))
df = df.drop(columns=del_cols)

# // pd.to_datetime()是修改日期的格式(以前是字符串，做不了加减之类的操作)
df['DATE'] = pd.to_datetime(df['DATE'], errors='coerce')

# // 将SNWD这一列的数据从毫米级改成厘米级
df['SNWD'] = df['SNWD'] / 10
df['TMAX'] = df['TMAX'] / 10
df['TMIN'] = df['TMIN'] / 10
df['TAVG'] = df['TAVG'] / 10
df['PRCP'] = df['PRCP'] / 10

# // drop是掉落、删除的意思，也就是把NA(空值)去掉，保留有效值
snow = df['SNWD'].dropna()
extreme = snow[snow > 200]
print(f'一共有{snow.count()}个雪深数据，其中最大值为{snow.max()}')
print(f'超过200厘米的雪深有{extreme.count()}个，占比{extreme.count() / snow.count():.2%}')

df.to_csv(OUT, index=False, encoding='utf-8-sig')
