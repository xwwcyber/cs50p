months = {
    "January":1,
    "February":2,
    "March":3,
    "April":4,
    "May":5,
    "June":6,
    "July":7,
    "August":8,
    "September":9,
    "October":10,
    "November":11,
    "December":12
}

while True:
    temp = input("Date: ").strip()
    try:    
        if len(temp.split('/')) == 3:
            month,day,year = temp.split('/')
            month = int(month)
            day = int(day)
            year = int(year)

            if  1 <= month <= 12 and  1 <= day <= 31:
                print(f"{year}-{month:02}-{day:02}")
                break

        else:
            month_day,year = temp.split(',')
            month,day = month_day.split(' ')

            if month in months:
                month = months[month]
                day = int(day)
                year = int(year)

                if 1 <= day <= 31:
                    print(f"{year}-{month:02}-{day:02}")
                    break

    except ValueError:
        pass