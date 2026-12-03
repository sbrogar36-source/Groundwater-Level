# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 10:55:58 2026

@author: sbrog
"""
#Imports basic tools
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
import pymannkendall as mk

plt.close('all')
#Location of the files in the computer, when using this code, replace with the correct address
RD_Delft = r'C:\Users\sbrog\OneDrive\Escritorio\GW_Dataset\neerslaggeg_DELFT_449.txt'
GWU01 = r'C:\Users\sbrog\OneDrive\Escritorio\GW_Dataset\GMW37E119979001_meetreeks.csv' #Located in TU Campus
GWR01 = r'C:\Users\sbrog\OneDrive\Escritorio\GW_Dataset\GMW37E119635001_meetreeks.csv'
GWR01 = "GMW37E119635001_meetreeks.csv"
#Opening data
GWLR1 = pd.read_csv(GWU01,sep=';')
GWLR2 = pd.read_csv(GWR01,sep=';')


rain = pd.read_csv(RD_Delft,header=17)


rain["YYYYMMDD"] =  pd.to_datetime(rain["YYYYMMDD"].astype(str),format = "%Y%m%d").dt.strftime('%Y-%m-%d') 


#Adding a column showing the change
GWLR1["delta"]= GWLR1["measurement"].diff(periods=1)
GWLR2["delta"]= GWLR2["meting"].diff(periods=1)
GWLR2["delta"] =GWLR2["delta"].shift(1) #incorporating a one time delay for infiltration

GWLR2 = GWLR2.fillna(0) #completes any non number entry with a 0
GWLR2.columns = ["date", "rural measurement","rural delta"]

#Extract matching rain data to available GW data
start_date = GWLR1['date'][0]
end_date = GWLR1['date'].iloc[-2]


mask = (rain['YYYYMMDD'] >= start_date) & (rain['YYYYMMDD'] <= end_date)
merge = rain.loc[mask]

range2 = (GWLR2['date'] >= start_date) & (GWLR2['date'] <= end_date)
merge2 = GWLR2.loc[range2]

#Dataframe Formatting and cleanup
merge = merge.drop(merge.columns[3:],axis=1)
merge = merge.drop("STN",axis=1)
merge.columns = ["date", "RD"]


#Merging groundwater data and rain data by matching date
result = pd.merge(merge,GWLR1, on="date", how="inner")
result = pd.merge(result,merge2, on="date", how="inner")

print(result.head())
fig,ax = plt.subplots()
ax.scatter(result["RD"].astype(float), result["delta"]*1000)
ax.scatter(result["RD"].astype(float), result["rural delta"]*1000)


b, a,r,pval,stderr = linregress(result["RD"].astype(float), result["delta"]*1000)
b2, a2,r2,pval2,stderr2 = linregress(result["RD"].astype(float), result["rural delta"]*1000)

# Create sequence of 100 numbers from 0 to 100
xseq = np.arange(0,500,1)

# Plot regression line
ax.plot(xseq, a + b * xseq, color="k", lw=2.5)
ax.plot(xseq, a2 + b2 * xseq, color="r", lw=2.5)


ax.set_xlabel("Rain [mm]")
ax.set_ylabel("Change in groundwater level [mm]")
print("regression coefficient:",r**2, "  P-value:",pval)
print("regression coefficient rural:",r2**2, "  P-value rural :",pval2)

plt.show()







"""
array = df["measurement"].to_numpy()
fig,ax =plt.subplots()
ax.plot(pd.to_datetime(df["date"]),df["measurement"])

# Set tick frequency for the x-axis
ax.set_xticks(pd.date_range( freq="Y"))
fig.autofmt_xdate()

plt.show()"""