def calcul_point(text: str) -> int:
    points = {1: ["a","e","i","o","u","l","n","s","t","r"], 2: ["d","g"], 3: ["b","c","m","p"], 4: ["f","h","v","y","w"], 5: ["k"], 8: ["j","x"], 10: ["q","z"]}

    result = 0
    for point in points:
        for letter in points[point]:
            result += text.count(letter)*point
    return result

print(calcul_point(input("Enter you'r word for calculate the number point of this: ")))