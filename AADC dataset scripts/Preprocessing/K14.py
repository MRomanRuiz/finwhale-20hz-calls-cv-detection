import pandas as pd
import numpy as np
from datetime import timedelta

original = pd.read_csv("Kerguelen2014.csv",delimiter=",")
original["date"] = original["Name"].str.replace("201_","")
original["date"] = original["date"].str.replace(".tiff","")
original["date"] = original["date"].str.replace("_"," ")
original["Hour"] = original["date"].str.split(" ").str[1]
original["date"] = original["date"].str.split(" ").str[0]
original["Hour"] = original["Hour"].str.replace("-",":")
original["Hour"] = original["date"] + " " + original["Hour"]
original["Hour"] = pd.to_datetime(original["Hour"],format = "%Y-%m-%d %H:%M:%S")
original["date"] = pd.to_datetime(original["date"],format = "%Y-%m-%d")

info = pd.read_csv('infoK14.csv',delimiter=",")
info = info.drop(['lat', 'lon'], axis=1)
info["date"] = pd.to_datetime(info["date"],format = "%Y-%m-%d")
info["dawn"] = pd.to_datetime(info["dawn"],format = "%Y-%m-%d %H:%M:%S")
info["sunrise"] = pd.to_datetime(info["sunrise"],format = "%Y-%m-%d %H:%M:%S")
info["sunset"] = pd.to_datetime(info["sunset"],format = "%Y-%m-%d %H:%M:%S")
info["dusk"] = pd.to_datetime(info["dusk"],format = "%Y-%m-%d %H:%M:%S")

data = pd.merge(info, original, on='date')
data = data[['Name', 'date', 'Hour', 'dawn', 'sunrise', 'sunset', 'dusk']]
data["Hour1"] = data["Hour"] + timedelta(hours=1)

dawn = data["Hour"] > data["dawn"]
dawn1 = data["Hour1"] > data["dawn"]
sunrise = data["Hour"] > data["sunrise"]
sunrise1 = data["Hour1"] > data["sunrise"]
sunset = data["Hour"] > data["sunset"]
sunset1 = data["Hour1"] > data["sunset"]
dusk = data["Hour"] > data["dusk"]
dusk1 = data["Hour1"] > data["dusk"]
control = np.zeros(len(dawn))
for i in range(0,len(dawn)):
    if (dusk[i]):
        control[i] = 4
    elif(sunset[i]):
        if(dusk1[i]):
            control[i] = -1
        else:
            control[i] = 3
    elif(sunrise[i]):
        if(sunset1[i]):
            control[i] = -1
        else:
            control[i] = 2
    elif(dawn[i]):
        if(sunrise1[i]):
            control[i] = -1
        else:
            control[i] = 1
    elif(~dawn[i]):
        control[i] = 4

cont = 0
for i in control:
    if i == -1:
        cont = cont + 1

period = []
for i in range(0,len(control)):
    if(control[i] == 1):
        period.append("Dawn")
    elif(control[i] == 2):
        period.append("Day")
    elif(control[i] == 3):
        period.append("Dusk")
    elif(control[i] == 4):
        period.append("Night")
    elif(control[i] == -1):
        period.append("InBetween")

# Define manually the periods that are assigned between two periods
period[1] = "Dusk"
period[7] = "Dusk" 
period[8] = "Dusk"
period[14] = "Dusk"
period[65] = "Dusk"
period[127] = "Dusk"
period[128] = "Dusk"
period[20] = "Dusk"
period[16] = "Day"
period[26] = "Day"
period[71] = "Dusk"
period[72] = "Dusk"
period[99] = "Dusk"
period[100] = "Night"
period[106] = "Day"
period[113] = "Dawn"
period[126] = "Day"
period[134] = "Day"
period[199] = "Dawn"

data["period"] = period
data = data.drop(["Hour1"],axis=1)

print(data["period"].values)