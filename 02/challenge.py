def cal(end):
    i=2
    while True:
        valid=0
        for nombre in range(1, end+1):
            if i%nombre == 0:
                valid+=1

        if valid == end:
            return i
        
        i+=1

print(cal(7))