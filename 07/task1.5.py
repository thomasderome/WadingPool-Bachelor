def bread():
    print("<//////////>")

def lettuce():
    print("~~~~~~~~~~~~")

def tomato():
    print("O O O O O O")

def ham():
    print("============")

def sandwitch(veg: bool, number):
    if number.isdigit():
        for i in range(number):
            bread()
            lettuce()
            
            if veg:
                lettuce()
                tomato()
            else: ham()
            tomato()

response = input("Is veg sandwich ? 1 is True, 2 is False: ")
num = input("Number of sandwitch: ")
if response == "1":
    sandwitch(True, int(num))
else:
    sandwitch(False, int(num))