load Kerguelen2014 detections
load Data_AADC hoursK14 daysK14 seasonsK14
hours = hoursK14;
days = daysK14;
seasons = seasonsK14;

day = 0; listDay = zeros(hours(1),1);
dawn = 0; listDawn = zeros(hours(2),1);
dusk = 0; listDusk = zeros(hours(3),1);
night = 0; listNight = zeros(hours(4),1);
contDay = 1; contDawn = 1; contDusk = 1; contNight = 1;

for i = 1:length(seasons)
    if (seasons(i) == "Summer")
        day = day + detections(i);
        listDay(contDay) = detections(i);
        contDay = contDay + 1;
    elseif (seasons(i) == "Autumn")
        dawn = dawn + detections(i);
        listDawn(contNight) = detections(i);
        contNight = contNight + 1;
    elseif (seasons(i) == "Winter")
        dusk = dusk + detections(i);
        listDusk(contDawn) = detections(i);
        contDawn = contDawn + 1;
    elseif (seasons(i) == "Spring")
        night = night + detections(i);
        listNight(contDusk) = detections(i);
        contDusk = contDusk + 1;
    end
end
results = [day; dawn; dusk; night];

figure
bar(results./hours)
set(gca, 'XTickLabel',{'Summer','Autumn','Winter','Spring'})
xlabel("Seasons")
ylabel("Pulses per hour")
title("Kerguelen 2014")