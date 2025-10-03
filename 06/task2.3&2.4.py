def and_check(check_in: list) -> bool:
    if all(check_in) == True:
        return True
    else:
        return False
    
def or_check(check_in: list) -> bool:
    if True in check_in:
        return True
    else:
        return False
    
def or_exclu(check_in: list) -> bool:
    if True in check_in and not all(check_in) == True:
        return True
    else:
        return False

l1 = [True, True]
l2 = [False, False]
l3 = [True, False]
l4 = [False, True]

print(and_check(l1), or_check(l1), or_exclu(l1))
print(and_check(l2), or_check(l2), or_exclu(l2))
print(and_check(l3), or_check(l3), or_exclu(l3))
print(and_check(l4), or_check(l4), or_exclu(l4))