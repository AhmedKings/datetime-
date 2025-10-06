def hotelcost(nights):
    return 150*nights
def carrent(days):
    return 146*days
def planeride(city):
    if city=="london":
        return 217
    elif city=="dubai":
        return 430
    elif city=="tokyo":
        return 456
def tripcost(city,days,nights):
    return hotelcost(nights)+carrent(days)+planeride(city)
print("total cost for the trip is",tripcost("london",2,3))