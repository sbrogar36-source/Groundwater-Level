import pandas as pd
import GroundwaterToolset as gt
import numpy as np
import datetime as dt

city = "AmsterdamRaw"
DataList = gt.Filter(code="Amsterdam")

for index in range(0,DataList.shape[0]):
    filename = DataList["name"][index]
    filename= filename.split("/")[1]

    df = pd.read_csv(f"AmsterdamRaw/{filename}")
    df.columns=["Time","A","B","Measurement","C","D","E","F","G"]
    measurement = df["Measurement"]
    date = pd.to_datetime(df["Time"].astype(str),format = "mixed",utc="True").dt.strftime('%Y-%m-%d') 

    data = {'date':date,
        'measurement': measurement.astype(str)}
    cleaned = pd.DataFrame(data)
    
    
    filename= filename.split(".")[0]
    print(filename)
    cleaned.to_csv(f"Amsterdam/{filename}.csv",index=False,sep=';')
