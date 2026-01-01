time = input("What's the meal time? ").strip().split(':')
hour = float(time[1]) / 60
hours = float(time[0])+hour

if 7 <= hours <= 8:
    print("breakfast time")
elif 12 <= hours <= 13:
    print("lunch time")
elif 18 <= hours <= 19:
    print("dinner time")
else:
    print("NO TIME")
