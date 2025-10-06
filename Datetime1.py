from datetime import date,datetime
a=date.today()
print("todays date is",a)
b=datetime.now()
print("todays date and time is",b)
print("date componants are",a.month,a.year,a.day,b.hour)