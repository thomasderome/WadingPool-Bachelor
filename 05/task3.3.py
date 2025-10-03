def filter(in_list: list, person: str):
    for day in in_list:
        if person in day:
            name = " ".join(day[2:])
            print(day[0], day[1], name)

day = [
["Monday","3:30PM","Joe","Sam"],
["Monday","4:30PM","Bob","Alice"],
["Tuesday","3:30PM","Joe","Bob","Alice","Sam"],
["Tuesday","9:30AM","Joe","Bob"]
]

filter(day, input('Input the person for search the day of meeting: '))