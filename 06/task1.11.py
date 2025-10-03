dict = {
"dalmatians": 101 ,
"pi": 3.14 ,
"beast": 666 ,
"life": 42 ,
"googol": 10^100 ,
"jordan": 23 ,
"life , the universe and everything": 42 ,
"emergency": 911 ,
"euler": 2.71828
}

big = None
for element in dict:
    if big is None or big < dict[element]:
        big=dict[element]

print(big)