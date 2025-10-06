def bread():
    print("<//////////>")

def lettuce():
    print("~~~~~~~~~~~~")

def tomato():
    print("O O O O O O")

def ham():
    print("============")


response = input("Number of sandwich: ")

if response.isdigit():
    for i in range(int(response)):
        bread()
        lettuce()
        tomato()
        ham()
        ham()
        bread()

else:
    print("I can't to this")