def clothing_advice(temp):
    if temp < 0:
        return 'Wear a down jacket'
    elif temp < 10:
        return 'Wear a warm coat'
    else:
        return 'A light jacket is fine'

if __name__ == '__main__':
    print(clothing_advice(-1))
