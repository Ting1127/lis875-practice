import weather_api
import advice

temp = weather_api.get_temp(43.07, -89.40)
tip = advice.clothing_advice(temp)
print('Madison now:', temp, "°C")
print(tip)

