# -*- coding: utf-8 -*-
"""
Ex.5

Days of the Month
"""

months = {1: 31, 
          2: 28,
          3: 31,
          4: 30,
          5: 31,
          6: 30,
          7: 31,
          8: 31,
          9: 30,
          10: 31,
          11: 30,
          12: 31 
  }

a=int(input("Enter your month number: "))
if a == 1:
    print("your month is jaunary")
elif a == 2:
    print("your month is February")
elif a == 3:
    print("your month is March")
elif a == 4:
    print("your month is April")
elif a == 5:
    print("your month is May")
elif a == 6:
    print("your month is June")
elif a == 7:
    print("your month is July") 
elif a == 8:
    print("the month is August")
elif a == 9:
    print("the month is September")
elif a == 10:
    print("the month is ctober")
elif a == 11:
    print("the month is November")
elif a == 12:
    print("the month is December")
else:
    print("your month is not valid")
    
print("this month has",months[a],"days")




