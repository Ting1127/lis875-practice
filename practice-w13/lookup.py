import weather_api
import advice

cities = {
    'madison': (43.07, -89.40),
    'taipei': (25.03, 121.56),
    'tokyo': (35.68, 139.69),
}

city = input('Which city? ').lower()

if city in cities:
    lat = cities[city][0]
    lon = cities[city][1]
    temp = weather_api.get_temp(lat, lon)
    tip = advice.clothing_advice(temp)
    print(city, temp, "°C -", tip)
else:
    print("Sorry, I don't know", city)