#Creates a summary dataframe aggregating all individual water taps for the city
import pandas as pd
import GroundwaterToolset as gt
import numpy as np

city = "Leeuwarden"
DataList = gt.Filter(code=city)

result = pd.read_csv(DataList["name"][0],sep=";",decimal=",")
result.columns= ["date","measurement"]
result["measurement"] =result["measurement"].astype(float)
for index in range(1,DataList.shape[0]):
    right =  pd.read_csv(DataList["name"][index],sep=";",decimal=",")
    right.columns = ["date",f"measurement{index}"]
    right[f"measurement{index}"] = right[f"measurement{index}"].astype(float)
    result = pd.merge(result,right, on="date",how="outer")
result["mean"] = result.drop(columns=["date"]).mean(axis=1)

gt.plot(result,"mean")