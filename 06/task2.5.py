def check(is_raining: bool, is_umbrella: bool, at_home: bool) -> bool:
    if is_raining and is_umbrella or at_home:
        return True
    else:
        return False

is_raining = True
is_umbrella = False
at_home = False
print(check(is_raining, is_umbrella, at_home))