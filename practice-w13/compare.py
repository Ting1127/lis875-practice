import weather_api
import advice

cities = {
    'Madison': [43.07, -89.40],
    'Taipei': [25.03, 121.56],
    'Tokyo': [35.68, 139.69],
}

for city in cities:
    lat = cities[city][0]
    lon = cities[city][1]
    temp = weather_api.get_temp(lat, lon)
    tip = advice.clothing_advice(temp)
    print(city, temp, "°C -", tip)