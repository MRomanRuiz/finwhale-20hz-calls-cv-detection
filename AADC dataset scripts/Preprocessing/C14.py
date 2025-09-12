import pandas as pd
import numpy as np
from datetime import timedelta

original = pd.read_csv("Casey2014.csv",delimiter=",")
original["date"] = original["Name"].str.replace("200_","")
original["date"] = original["date"].str.replace(".tiff","")
original["date"] = original["date"].str.replace("_"," ")
original["Hour"] = original["date"].str.split(" ").str[1]
original["date"] = original["date"].str.split(" ").str[0]
original["Hour"] = original["Hour"].str.replace("-",":")
original["Hour"] = original["date"] + " " + original["Hour"]
original["Hour"] = pd.to_datetime(original["Hour"],format = "%Y-%m-%d %H:%M:%S")
original["date"] = pd.to_datetime(original["date"],format = "%Y-%m-%d")

info = pd.read_csv('infoC14.csv',delimiter=",")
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
period[2] = "Dusk"
period[18] = "Day"
period[59] = "Night"
period[65] = "Day"
period[66] = "Night"
period[72] = "Dusk"
period[78] = "Dusk"
period[95] = "Day"
period[102] = "Day"
period[108] = "Dawn"
period[112] = "Night"
period[118] = "Day"
period[139] = "Night"
period[140] = "Night"
period[146] = "Day"
period[165] = "Day"
period[167] = "Dusk"
period[171] = "Dawn"

data["period"] = period
data = data.drop(["Hour1"],axis=1)

print(data["period"].values)