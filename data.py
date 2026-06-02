import pandas as pd
from pathlib import Path

# 1. 读取数据
csv_path = Path("D:/程序设计/phase2/nasa_power_beijing_2024_casefile.csv")
df_clean = pd.read_csv(csv_path, skiprows=12)

# 2. 转换数值列为数值类型
# 理由：确保数据类型正确，便于后续计算
numeric_cols = ["T2M", "RH2M", "PRECTOTCORR", "ALLSKY_SFC_SW_DWN"]
for col in numeric_cols:
    df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")

# 3. 处理日期列
# 理由：将字符串日期转换为日期类型，便于按时间分析
# 注意：CSV文件中日期分为YEAR、MO、DY三列，需要组合
df_clean['date'] = pd.to_datetime(
    df_clean['YEAR'].astype(str) + 
    df_clean['MO'].astype(str).str.zfill(2) + 
    df_clean['DY'].astype(str).str.zfill(2), 
    format='%Y%m%d'
)

# 4. 重命名列
# 理由：使用更清晰的列名，提高可读性
rename_map = {
    "T2M": "Temperature",
    "RH2M": "Humidity",
    "PRECTOTCORR": "Precipitation",
    "ALLSKY_SFC_SW_DWN": "Solar_Radiation"
}
df_clean.rename(columns=rename_map, inplace=True)

# 5. 添加月份信息
# 理由：为后续的 groupby 操作做准备
df_clean['month'] = df_clean['date'].dt.month
df_clean['month_name'] = df_clean['date'].dt.month_name()

# 6. 显示整理后的数据
tidy_cols = ['date', 'month', 'month_name', 'Temperature', 'Humidity', 'Precipitation', 'Solar_Radiation']
print("整理后的 tidy 表（前5行）：")
print(df_clean[tidy_cols].head())
print("\n数据类型：")
print(df_clean[tidy_cols].dtypes)