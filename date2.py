import random
import time

def getRandomDate(startDate, endDate):
    print("Printing random date between", startDate, "and", endDate)

    randomGenerator=random.random()
    date_format='%m/%d/%Y'
    startTime= time.mktime(time.strptime(startDate, date_format))
    endTime= time.mktime(time.strptime(endDate, date_format))

    random_time=startTime + randomGenerator * (endTime - startTime)
    random_date=time.strftime(date_format, time.localtime(random_time))
    return random_date
print("Random Date is : ", getRandomDate("01/01/2000", "01/01/2025"))
