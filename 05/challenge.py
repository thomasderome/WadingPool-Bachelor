import time

def gen_list_random(seed: int) -> list:
    random_list = []
    new_seed = seed
    for i in range(1000001):
        new_seed=(87*new_seed + 1286)%145565234
        random_list.append(new_seed)
    
    return random_list

result = gen_list_random(int(input('Enter seed: ')))
start = time.time()
result.sort()
print(f"The time of sort is {time.time()-start}s")

