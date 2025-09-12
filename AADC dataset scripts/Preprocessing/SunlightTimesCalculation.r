library(stringr)
library(suncalc)
library(lubridate)

data <- read.csv('Casey2017.csv') # CSV with dates in format YYYYMMDD
info = data.frame()

for (i in 1:nrow(datos)){
  value <- data[i,]

  # Kerguelen data
  # value <- str_remove(value,"200_")
  # data <- getSunlightTimes(date = datetimeData, lat = -62.38, lon = 81.796, keep = c("dawn", "sunrise","sunset","dusk"), tz = "UTC")
  # UTC + 5

  value <- str_remove(value,".tiff")
  values <- unlist(str_split(value,"_"))
  datetimeData <- as.Date(values[1], format = "%Y%m%d")
  
  data <- getSunlightTimes(date = datetimeData, lat = -63.7955, lon = 11.78716, keep = c("dawn", "sunrise","sunset","dusk"), tz = "UTC")
  
  # UTC + 1
  data$dawn = data$dawn + hours(1)
  data$dusk = data$dusk + hours(1)
  data$sunrise = data$sunrise + hours(1)
  data$sunset = data$sunset + hours(1)
  
  info <- rbind(info,data)
}

# write.csv(info, "infoC17.csv", row.names=FALSE)