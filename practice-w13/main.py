import weather_api

temp = weather_api.get_temp(43.07, -89.40)
print('Madison now:', temp, "°C")
