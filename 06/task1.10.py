super_hereos = {'Batman': {'id': 1, 'aliases': ['Bruce Wayne', 'Dark knight', 'Caped Crusader'], 'location': {'number': 1007, 'street': 'Mountain Drive', 'city': 'Gotham'}}, 'Superman': {'id': 2, 'aliases': ['Kal - El', 'Clark Kent', 'The Man of Steel'], 'location': {'number': 344, 'street': 'Clinton Street', 'apartment ': '3D', 'city': 'Metropolis'}}, 'Wolverine': {'id': 3}}

for super_hereo in super_hereos:
    print(f"{super_hereo}:")
    if super_hereos[super_hereo].get('aliases', None):
        for alias in super_hereos[super_hereo]['aliases']:
            print(alias)
    else:
        print("No aliases found")
    print(' ')
