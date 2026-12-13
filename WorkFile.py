# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 15:06:56 2026

@author: sbrog
"""
import GroundwaterToolset as gt
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

LeeuwardenData = pd.read_csv("Leeuwarden/LeeuwardenSummaryTable.csv",sep=',',decimal=".")
gt.plot(LeeuwardenData,"mean","Leeuwarden")

"""


RD_Delft = 'Datasets/neerslaggeg_DELFT_449.txt'
GWU01 = 'Datasets/GMW37E119979001_meetreeks.csv' #Located in TU Campus
GWR01 = 'Datasets/GMW37E119635001_meetreeks.csv'

Dataframe = gt.read(GWU01,RD_Delft)

n = Dataframe["measurement"].to_numpy()
gt.plot(Dataframe)
gt.MannKendall(Dataframe)
"""



