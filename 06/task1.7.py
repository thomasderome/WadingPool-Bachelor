def find_types(pokemon_name: str) -> str:
    types = {"Fire": ["Charmender", "Scovillain"], "Grass": ["Bulbausar", "Leafeaon", "Scovillain"], "Electric": ["Pikachu"]}
    
    type_result = ""
    for type in types:
        if pokemon_name in types[type]:
            type_result+=f"{type} "

    return type_result

print(find_types("Pikachu"))
print(find_types("Scovillain"))