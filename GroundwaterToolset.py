# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 14:32:44 2026

@author: sbrog
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from datetime import datetime
import pymannkendall as mk
from scipy.ndimage import gaussian_filter




def read(groundwaterdataset,raindataset,label,delay=0):

    rain = pd.read_csv(raindataset,header=17)
    rain["YYYYMMDD"] =  pd.to_datetime(rain["YYYYMMDD"].astype(str),format = "%Y%m%d").dt.strftime('%Y-%m-%d') 

    Dataset = pd.read_csv(groundwaterdataset,sep=';',index_col=0) 
    Dataset = Dataset[["mean","std"]].reset_index()
    Dataset["date"] = pd.to_datetime(Dataset["date"], errors="coerce")  
    Dataset = Dataset.dropna(subset=["date"]).reset_index(drop=True)   
    Dataset["date"] = Dataset["date"].dt.strftime('%Y-%m-%d')           
    Dataset["delta"]=round(Dataset["mean"].diff(periods=1-delay),3)

    start_date = Dataset['date'][0]
    end_date = Dataset['date'].iloc[-1]


    mask = (rain['YYYYMMDD'] >= start_date) & (rain['YYYYMMDD'] <= end_date)
    merge = rain.loc[mask]

    #Dataframe Formatting and cleanup
    merge = merge.drop(merge.columns[3:],axis=1)
    merge = merge.drop("STN",axis=1)
    merge.columns = ["date", "RD"]

    #Merging groundwater data and rain data by matching date
    result = pd.merge(merge,Dataset, on="date", how="inner")
    result = result.dropna(subset=["RD","mean","std","delta"])
    result.to_csv(f"Summary/{label}OverviewDataframe.csv",sep=";")
    return result

def compile(city):

    DataList = Filter(code=city)

    series_list = []
    for index in range(0,DataList.shape[0]):

        right =  pd.read_csv(DataList["name"][index],sep=";",decimal=",")
        right.columns = ["date",f"measurement{index}"]
        right["date"] = pd.to_datetime(right["date"])
        #This part was thanks to AI otherwise my computer was overwhelmed
        s = pd.to_numeric(right[f"measurement{index}"], errors="coerce").astype("float32")
        s.index = right["date"]
        s.name = f"measurement{index}"
        s = s[~s.index.duplicated(keep="last")]
        series_list.append(s)

    result = pd.concat(series_list, axis=1, join="outer")
    result["mean"] = result.mean(axis=1)
    result["std"] =result.drop(["mean"],axis=1).std(axis=1).fillna(0)

    result.to_csv(f"{city}/{city}SummaryTable.csv",sep=";",index_label="date")
    return(result)

def scatter(City,Dataset,Regression=False):
    fig,ax = plt.subplots()
    x = Dataset["RD"].astype(float) / 10
    y =Dataset["delta"]*1000
    ax.scatter(x,y )

    if Regression:
        b, a,r,pval,stderr = linregress(Dataset["RD"].astype(float)/10, Dataset["delta"]*1000)
        print(a,b)
        # Create sequence of 100 numbers from 0 to 100
        xseq = np.arange(0,50,1)
    
        # Plot regression line
        ax.plot(xseq, a + b * xseq, color="k", lw=2.5)
        
        print("regression coefficient:",r**2, "  P-value:",pval)
        #print("regression coefficient rural:",r2**2, "  P-value rural :",pval2)

    ax.set_xlabel("Rain [mm]")
    ax.set_ylabel("Change in groundwater level [mm]")
    ax.set_title(f"{City} Rain Against Change in Groundwater")
    fig.savefig(f"Figures/{City}ScatterPlotRainfall.png")

def plot(Dataset,y_name,label,std=False):
    
    fig,ax =plt.subplots()
 

    ax.plot(pd.to_datetime(Dataset["date"]),Dataset[y_name])
   
    # Set tick frequency for the x-axis

    fig.autofmt_xdate()

    fig.savefig(f"Figures/{label}TimeSeriesGWChange.png")

def plot2(Dataset,y_name,label,std=False):    
    fig,ax =plt.subplots()
    x = pd.to_datetime(Dataset["date"])
    y = Dataset[y_name].to_numpy()
    y_filtered  =gaussian_filter(y,sigma=2)
    error = Dataset["std"].to_numpy()
    ax.plot(x,y_filtered)
   
    # Set tick frequency for the x-axis
    if std:

        upper = gaussian_filter(y+error,sigma=1)
        lower = gaussian_filter(y-error,sigma=1)
        plt.fill_between(x, upper, lower, color='teal', alpha=0.2)
    fig.autofmt_xdate()

    fig.savefig(f"Figures/{label}TimeSeriesGWChange.png")

def MannKendall(Dataset,Significance = 0.05):
    array = Dataset["mean"].interpolate(method="linear").bfill().ffill().to_numpy()
    print(array)
    trend, h, p, z, Tau, s, var_s, slope, intercept= mk.seasonal_test(array,period=365)
    return trend,p,slope

def Filter(cityORsurface = True,code="delft",Index_DF="Legend.csv"):

    df = pd.read_csv("Legend.csv",header=2)
    if cityORsurface:
        filtered_df = df[df["city"]== code].reset_index(drop=True)
    elif not cityORsurface:
        filtered_df = df[df["surface"]== code].reset_index(drop=True)

    return filtered_df

def MultipleAnalysis(Filtered_DF):#runs pymankendall for a subset of the Legend Dataframe
    result = pd.DataFrame(columns=["Filename","City","Trend","P-value","slope"])

    for i in range(0,Filtered_DF.shape[0]):
        
        name = Filtered_DF.loc[i,"name"]
        location = Filtered_DF.loc[i,"city"]
        df=read(name,location)
        trend,p,slope =MannKendall(df)
        result = result.append(pd.DataFrame([name,location,trend,p,slope]))

    return result
        

