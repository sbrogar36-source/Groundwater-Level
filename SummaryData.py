#Creates a summary dataframe aggregating all individual water taps for the city
import pandas as pd
import GroundwaterToolset as gt
import numpy as np




city = "Amsterdam"
DataList = gt.Filter(code=city)


series_list = []
for index in range(0,DataList.shape[0]):

    right =  pd.read_csv(DataList["name"][index],sep=";",decimal=",")
    right.columns = ["date",f"measurement{index}"]
    right["date"] = pd.to_datetime(right["date"])
    s = pd.to_numeric(right[f"measurement{index}"], errors="coerce").astype("float32")
    s.index = right["date"]
    s.name = f"measurement{index}"

  # Deduplicate timestamps per file if needed before aligning
    s = s[~s.index.duplicated(keep="last")]
    series_list.append(s)

result = pd.concat(series_list, axis=1, join="outer")
result["mean"] = result.mean(axis=1)
print(result.head())
print(result.index)
result.to_csv(f"{city}/{city}SummaryTable.csv",sep=";")
gt.plot(result,"mean",city)