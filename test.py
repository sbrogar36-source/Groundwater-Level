import GroundwaterToolset as gt
import pandas as pd

rain = pd.read_csv("Datasets/neerslaggeg_DELFT_449.txt",header=17)
rain["YYYYMMDD"] =  pd.to_datetime(rain["YYYYMMDD"].astype(str),format = "%Y%m%d").dt.strftime('%Y-%m-%d') 
rain = rain.fillna(0)
print(rain.head())
Value = rain.loc[7,"   RD"]
print(Value)