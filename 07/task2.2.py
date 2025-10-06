def recursive(index = 0, temp = None, text = None):
    if (temp and text) is None:
        text = input("Enter your text: ").lower() # get text and lower the letter
        for ponct in """!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~ """: # remove all ponctuation and space
            text = text.replace(ponct, "")

        temp = text.split()
        text = text[::-1].split() # reverse le text


recursive()