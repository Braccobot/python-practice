favorite_places = {
    'mario' : ['mushroom kingdom, here we go', 'sewers'],
    'sasuke' : ['dark places', 'home'],
    'gwyn' : ['undead burg', 'blightown', 'painted world of ariamis'],
}

for person, places in favorite_places.items():
    print(f"\n{person.title()}'s favorite places are:")
    for place in places:
        print(f"\t{place.title()}")