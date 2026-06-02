import streamlit as st
import pandas as pd
from pathlib import Path

def load_data():
    """加载并处理数据"""
    csv_path = Path("D:/程序设计/phase2/nasa_power_beijing_2024_casefile.csv")
    df_clean = pd.read_csv(csv_path, skiprows=12)
    
    # 转换数值列为数值类型
    numeric_cols = ["T2M", "RH2M", "PRECTOTCORR", "ALLSKY_SFC_SW_DWN"]
    for col in numeric_cols:
        df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")
    
    # 处理日期列
    df_clean['date'] = pd.to_datetime(
        df_clean['YEAR'].astype(str) + 
        df_clean['MO'].astype(str).str.zfill(2) + 
        df_clean['DY'].astype(str).str.zfill(2), 
        format='%Y%m%d'
    )
    
    # 重命名列
    rename_map = {
        "T2M": "Temperature",
        "RH2M": "Humidity",
        "PRECTOTCORR": "Precipitation",
        "ALLSKY_SFC_SW_DWN": "Solar_Radiation"
    }
    df_clean.rename(columns=rename_map, inplace=True)
    
    # 添加月份信息
    df_clean['month'] = df_clean['date'].dt.month
    df_clean['month_name'] = df_clean['date'].dt.month_name()
    
    return df_clean

# 设置页面标题
st.title("NASA POWER 北京气象数据")
st.subheader("2024年北京地区气象数据可视化")

# 加载数据
df = load_data()

# 显示数据预览
st.write("## 数据预览")
st.dataframe(df.head(10))

# 显示统计信息
st.write("## 统计信息")
st.write(df.describe())

# 按月份分组统计
st.write("## 月度统计")
monthly_stats = df.groupby('month_name').agg({
    'Temperature': ['mean', 'min', 'max'],
    'Humidity': ['mean', 'min', 'max'],
    'Precipitation': ['sum', 'mean'],
    'Solar_Radiation': ['mean', 'sum']
})
st.dataframe(monthly_stats)

# 温度趋势图
st.write("## 温度趋势")
st.line_chart(df, x='date', y='Temperature')

# 湿度趋势图
st.write("## 湿度趋势")
st.line_chart(df, x='date', y='Humidity')

# 降水量柱状图
st.write("## 降水量分布")
st.bar_chart(df, x='date', y='Precipitation')

# 太阳辐射趋势
st.write("## 太阳辐射趋势")
st.line_chart(df, x='date', y='Solar_Radiation')
