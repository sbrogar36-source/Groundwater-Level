import GroundwaterToolset as gt
import pandas as pd

import matplotlib.pyplot as plt

def read(groundwaterdataset,raindataset,label,delay=0):

    rain = pd.read_csv(raindataset,header=17)
    rain["YYYYMMDD"] =  pd.to_datetime(rain["YYYYMMDD"].astype(str),format = "%Y%m%d").dt.strftime('%Y-%m-%d') 

    Dataset = pd.read_csv(groundwaterdataset,sep=';',index_col=0) 
    print(Dataset.index)
    Dataset = Dataset[["mean"]].reset_index()
    Dataset["date"] = pd.to_datetime(Dataset["date"], errors="coerce")  
    Dataset = Dataset.dropna(subset=["date"]).reset_index(drop=True)  
    Dataset["date"] = Dataset["date"].dt.strftime('%Y-%m-%d')
    Dataset["delta"]=round(Dataset["mean"].diff(periods=1-delay),3)

    start_date = Dataset["date"][0]
    end_date = Dataset["date"].iloc[-1]

    mask = (rain['YYYYMMDD'] >= start_date) & (rain['YYYYMMDD'] <= end_date)
    merge = rain.loc[mask]

    #Dataframe Formatting and cleanup
    merge = merge.drop(merge.columns[3:],axis=1)
    merge = merge.drop("STN",axis=1)

    merge.columns = ["date", "RD"]

    #Merging groundwater data and rain data by matching date
    result = pd.merge(merge,Dataset, on="date", how="inner")
    result = result.dropna(subset=["RD","mean","delta"])
    result.to_csv(f"Summary/{label}OverviewDataframe.csv",sep=";")
    return result

#L_Rain = "Eindhoven/raindata/neerslaggeg_EINDHOVEN-VLIEGBASIS_919.txt"
#L_Ground ="Eindhoven/EindhovenSummaryTable.csv"
#f = gt.compile("Eindhoven")
#f = gt.read(L_Ground,L_Rain,"TESTHOVEN")
test = pd.read_csv("Summary/TESTHOVENOverviewDataframe.csv",sep=';')

gt.plot2(test,"mean","TESTHOVEN",std=True)
