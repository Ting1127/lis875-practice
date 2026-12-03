def clothing_advice(temp):
    if temp < 0:
        return 'Wear a down jacket'
    elif temp < 10:
        return 'Wear a warm coat'
    elif temp < 25:
        return 'A light jacket is fine'
    else:
        return 'T-shirt weather'

if __name__ == '__main__':
    print(clothing_advice(-1))
