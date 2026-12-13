"""
只做一件事：读 data\all_raw.csv，输出一份体检报告。不改数据。

六项检查
#	检查什么	用什么
1	行数、列数	df.shape
2	每列有多少空值	df.isna().sum()
3	日期最早、最晚	df["DATE"].min() / .max()
4	有多少个不同的站	df["STATION"].nunique()
5	有多少完全重复的行	df.duplicated().sum()
6	雪深（SNWD）的分布	df["SNWD"].describe()
第 2 项和第 6 项会打印出一大坨（16 行、8 行），正常。

输出大概长这样
行数: 650116    列数: 16

=== 各列空值 ===
PRCP     412000
SNWD     598000
...

=== 时间范围 ===
1951-01-01  ~  2025-xx-xx

=== 站点数 ===
27

=== 重复行 ===
0

=== 雪深分布 ===
count / mean / std / min / 25% / 50% / 75% / max
"""

from pathlib import Path
import pandas as pd

csv_file = Path(__file__).parent.parent / 'data' / 'all_raw.csv'
df = pd.read_csv(csv_file)
print(f'行数: {df.shape[0]}    列数: {df.shape[1]}')
print()
print('=== 各列空值 ===')
print(df.isna().sum())

min_date = df['DATE'].min()
max_date = df['DATE'].max()

print()
print('=== 时间范围 ===')
print(f'{min_date}  ~  {max_date}')
print()
print('=== 站点数 ===')
print(df['STATION'].nunique())
print()
print('=== 重复行 ===')
print(df.duplicated().sum())
print()
print('=== 雪深分布 ===')
print(df['SNWD'].describe())
