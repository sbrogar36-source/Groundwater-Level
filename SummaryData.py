#Creates a summary dataframe aggregating all individual water taps for the city
import pandas as pd
import GroundwaterToolset as gt


city = "Eindhoven"
DataList = gt.Filter(code=city)
print(DataList.head())

result = pd.read_csv(DataList["name"][0],sep=";")
for index in range(1,DataList.shape[0]):
    right =  pd.read_csv(DataList["name"][index],sep=";")
    print(right.head(2))
    #result = pd.merge(result, right, on="date")
print(result.head())