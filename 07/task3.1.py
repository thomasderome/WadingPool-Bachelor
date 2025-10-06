def passcheck(func, n_verif: int, password: str) -> bool:
    try:
        print(func(password, n_verif))

    except TypeError as e:
        print(f"Merci de bien repsecter les inputs, une erreur c'est produite à cause de cela!: {e}")
    except Exception as e:
        print(f"Erreur inconnue: {e}")

def funa(text: str, minimum_condi: int) -> bool:
    if len(text) >= minimum_condi:
        return True
    else: 
        return False
    
def funb(text: str, min_condi: int) -> bool:
    temp_count = 0
    for special in """!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~""":
        temp_count+=text.count(special)
        if temp_count >= min_condi: return True

    return False

def func(text: str, min_condi: int) -> bool:
    temp_count = 0
    for digit in "0123456789":
        temp_count+=text.count(digit)
        if temp_count >=min_condi: return True

    return False

passcheck(funa, 5, 5)
passcheck(funb, 2, "jesais*pas^$**")
passcheck(func, 3, "jesais*pas^$**")