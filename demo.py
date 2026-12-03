import pandas as pd
import matplotlib.pyplot as plt
import GroundwaterToolset as gt

RD_Delft = 'Datasets/neerslaggeg_DELFT_449.txt'
Df = pd.read_csv("Datasets/GMW37E119635001_meetreeks.csv",sep=';')
print(Df.head())
Df.columns = ["date","measurements"]
print(Df.head())
"""
fig,ax =plt.subplots()
ax.plot(pd.to_datetime(Df["date"]),Df["measurements"])
fig.autofmt_xdate()
fig.savefig("plot.png")"""

Df = gt.read("Datasets/GMW37E119979001_meetreeks.csv",RD_Delft)
gt.scatter(Df,True)