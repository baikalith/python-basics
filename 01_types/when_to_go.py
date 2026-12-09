hour = 8
minute = 0
road = 55
total_minute = (hour * 60 + minute - road)
departure_hour = total_minute // 60
departure_minute = total_minute % 60
print(f"Выезжать в {departure_hour:02}:{departure_minute:02}")