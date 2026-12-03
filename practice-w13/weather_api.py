import requests

def get_temp(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        'latitude': lat,
        'longitude': lon,
        'current': 'temperature_2m',
        'timezone': 'America/Chicago'
    }
    response = requests.get(url, params=params)
    data = response.json()
    return data['current']['temperature_2m']

if __name__ == '__main__':
    print('test: Madison now', get_temp(43.07, -89.40), "°C")
