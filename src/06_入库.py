"""
任务：src/06_入库.py
输入：data / clean.csv（650,116 行 × 11 列） 输出：data / snow.db（一个数据库文件）

第 1 步：读 CSV
第 2 步：连接数据库
第 3 步：把表写进去
第 4 步：用 SQL 验证（这一步最重要）
"""

from pathlib import Path
import pandas as pd
import sqlite3

IN = Path(__file__).parent.parent / 'data' / 'clean.csv'
OUT = Path(__file__).parent.parent / 'data' / 'snow.db'

df = pd.read_csv(IN)

# // sqlite3.connect()这个函数相当于是你告诉python，”我要对OUT这个文件进行操作了“
conn = sqlite3.connect(str(OUT))

# // df原本格式不能直接转变db文件，需要用SQLite的接口进行转换
# // if_exists='replace' 就是如果存在该文件，就替换掉
df.to_sql('observations', conn, if_exists='replace', index=False)

# // observations是程序运行时才创建的，所有静态检查会报错，不用管
# // 从observations这张表中数一共有多少行，结果记作n
print(pd.read_sql('SELECT COUNT(*) AS n FROM observations', conn))
print()

# // observations这张表的前五行，所有列都要
print(pd.read_sql('SELECT * FROM observations LIMIT 5', conn))
print()

# // 按站点STATION分组，每组数一下有多少行，结果记作”条数“，按照条数从大到小排序。DESC(descending下降的、降序)
print(pd.read_sql('SELECT STATION, COUNT(*) AS 条数 FROM observations GROUP BY STATION ORDER BY 条数 DESC', conn))
print()

# // 从observations这个表中，取DATE这一列的最小值和最大值
print(pd.read_sql('SELECT MIN(DATE) AS 最早, MAX(DATE) AS 最晚 FROM observations', conn))
