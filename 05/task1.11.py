firt_list=[1,2,3]
second_list=[4,5,6]

print([*firt_list, *second_list])
firt_list.extend(second_list)
print(firt_list)