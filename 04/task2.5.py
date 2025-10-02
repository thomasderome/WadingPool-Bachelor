n_bottles = 99
for n in range(n_bottles, 0, -1):
  print(f"{n} bottles of beer on the wall.")
  print(f"{n} bottles of beer.")
  print("Take one down, pass it around,")
  print(f"{n-1} bottles of beer on the wall\n")
