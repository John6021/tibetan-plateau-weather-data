"""
07_查询.py —— 5 个分析查询
每个查询一个函数，函数只做一件事：拿到连接 → 跑 SQL → 返回 DataFrame
"""

import sqlite3
from pathlib import Path
import pandas as pd

# // 加上这一行pandas就会按“东亚字符宽度”对齐，中文占2格
pd.set_option('display.unicode.east_asian_width', True)

# // resolve()确保路径是绝对路径，并规范化路径，以后统一写上
DB = Path(__file__).resolve().parent.parent / 'data' / 'snow.db'


# // db(database)数据库，对db文件不能直接进行操作，要经过“连接”这个接口，这点要牢记
def get_conn():
    """
    连数据库，每次要查之前调用该函数一次
    """
    return sqlite3.connect(str(DB))


def top_hot(n=10):
    """
    全表TMAX最高的n条，显示站点、日期、最高温度
    """
    conn = get_conn()

    # // 由于有些数据是空值，所以要用WHERE TMAX IS NOT NULL筛选掉这些数据才行
    # // 对于长段语法最好分段写，写在一行不方便看也不清晰
    sql = """
        SELECT STATION, DATE, TMAX
        FROM observations
        WHERE TMAX IS NOT NULL
        ORDER BY TMAX DESC
        LIMIT ?
    """

    # // params(parameters参数)
    df = pd.read_sql(sql, conn, params=[n])
    conn.close()
    return df


def top_cold(n=10):
    """
    全表TMIN最低的n条，显示站点、日期、最低温度
    """
    conn = get_conn()

    # // ORDER BY ... 后面ASC是默认存在的，也就是按顺序排序
    sql = """
        SELECT STATION, DATE, TMIN
        FROM observations
        WHERE TMIN IS NOT NULL
        ORDER BY TMIN
        LIMIT ?
    """
    df = pd.read_sql(sql, conn, params=[n])
    conn.close()
    return df


def station_avg_temp():
    """
    记录2000年及以后每个站每年的平均气温
    """
    conn = get_conn()

    # // substr(DATE, 1, 4)是只DATE这列取从第1个往后4个数
    # // ORDER BY ..., ... 排序有先后顺序，写在前面的先排序，然后后面的再排序
    sql = """
        SELECT STATION, substr(DATE, 1, 4) AS 年份, AVG(TAVG) AS 平均气温
        FROM observations
        WHERE DATE >= '2000-01-01' AND TAVG IS NOT NULL
        GROUP BY STATION, substr(DATE, 1, 4)
        ORDER BY 年份, STATION
    """
    df = pd.read_sql(sql, conn)
    conn.close()
    return df


def snow_monthly():
    """
    记录每个月有多少组有雪深记录的个数，并计算每月的平均雪深
    """
    conn = get_conn()

    # //ROUND(AVG(SNWD), 2)是指四舍五入保留两位小数
    sql = """
        SELECT substr(DATE, 6, 2) AS 月份, COUNT(*) AS 条数, ROUND(AVG(SNWD), 2) AS 平均雪深
        FROM observations
        WHERE SNWD IS NOT NULL
        GROUP BY substr(DATE, 6, 2)
        ORDER BY 月份
    """
    df = pd.read_sql(sql, conn)
    conn.close()
    return df


def snow_vs_temp():
    """
    只看有雪深记录的行，按 TAVG 分成几档，
    统计每一档有多少条雪深记录、平均雪深多少
    """
    conn = get_conn()

    sql = """
        SELECT
            CASE
                WHEN TAVG < -10 THEN '1.极寒(小于-10度)'
                WHEN TAVG <= -5 THEN '2.严寒(-10到-5度)'
                WHEN TAVG <= 0 THEN '3.寒冷(-5到0度)'
                WHEN TAVG <= 5 THEN '4.凉爽(0到5度)'
                ELSE '5.温暖(大于5度)'
            END AS '温度档',
            COUNT(*) AS 雪深数量,
            ROUND(AVG(SNWD), 2) AS 平均雪深
        FROM observations
        WHERE SNWD IS NOT NULL AND TAVG IS NOT NULL
        GROUP BY 温度档
        ORDER BY 温度档
    """
    df = pd.read_sql(sql, conn)
    conn.close()
    return df


if __name__ == '__main__':
    print(top_hot(5))
    print(top_cold(5))
    print(station_avg_temp())
    print(snow_monthly())
    print(snow_vs_temp())
