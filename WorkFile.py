# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 15:06:56 2026

@author: sbrog
"""
import GroundwaterToolset as gt
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

Eindhoven = "Eindhoven/EindhovenSummaryTable.csv"
Amsterdam = "Amsterdam/AmsterdamSummaryTable.csv"
Leeuwarden = "Leeuwarden/LeeuwardenSummaryTable.csv"
EindhovenRain = "Eindhoven/raindata/neerslaggeg_EINDHOVEN_902.txt"
AmsterdamRain = "Amsterdam/Raindata amsterdam/neerslaggeg_AMSTERDAM_441.txt"
LeeuwardenRain = "Leeuwarden/Raindata/neerslaggeg_LEEUWARDEN_041.txt"

Recompile =False


Tags = ["Eindhoven","Amsterdam","Leeuwarden"]
Cities = [Eindhoven,Amsterdam,Leeuwarden]
Rain = [EindhovenRain,AmsterdamRain,LeeuwardenRain]
MannKendallResult = pd.DataFrame(columns=["City","Trend","P-Value","Slope"])

if Recompile:
    for i in Tags:gt.compile(i)

for i in range(0,len(Cities)):

    Combined = gt.read(Cities[i],Rain[i])
    print(Combined.head())
    #trend,p,slope= gt.MannKendall(Combined)
    #MannKendallResult = MannKendallResult.append(pd.DataFrame([Tags[i],trend,p,slope]))
    gt.scatter(Tags[i],Combined,Regression=True)

MannKendallResult.to_csv("MannKendallResultTable.csv",sep=";")





"""

LeeuwardenData = pd.read_csv("Eindhoven/EindhovenSummaryTable.csv",sep=',',decimal=".")
gt.plot(LeeuwardenData,"mean","Eindhoven")



RD_Delft = 'Datasets/neerslaggeg_DELFT_449.txt'
GWU01 = 'Datasets/GMW37E119979001_meetreeks.csv' #Located in TU Campus
GWR01 = 'Datasets/GMW37E119635001_meetreeks.csv'

Dataframe = gt.read(GWU01,RD_Delft)

n = Dataframe["measurement"].to_numpy()
gt.plot(Dataframe)
gt.MannKendall(Dataframe)
"""



