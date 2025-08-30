def hotelCost(nights):
    return 140 * nights
def planeRideCost(city):
    if "Charlotte" == city:
        return 183
    elif "Tampa" == city:
        return 220
    elif "Pittsburgh" == city:
        return 222
    elif "Los Angeles" == city:
        return 475

def rentalCarCost(days):
    if days>=7:
        return 40*days - 50
    elif days>=3:
        return 40*days - 20
    else:
        return 40*days
    
def tripCost(city,days,spendingMoney):
    return rentalCarCost(days) + hotelCost(days) + planeRideCost(city) + spendingMoney

print("Cost of rental car:",rentalCarCost(5))

print("Cost of plane ride:",planeRideCost("Los Angeles"))

print("Cost of hotel:",hotelCost(7))

print("Total cost of trip:",tripCost("Los Angeles",7,500))

  