cities ={
    'rome' : {
        'country' : 'italy',
        'population' : 2_500_000,
        'fact' : 'all roads lead to rome'
    },
    'tokyo' : {
        'country' : 'japan numbah one',
        'population' : 14_000_000,
        'fact' : 'sugoi'
    },
    'valencia' : {
        'country' : 'spain',
        'population' : 800_000,
        'fact' : 'spanish people are subhumans'
    }
}

for city, city_info in cities.items():
    print(f"\n{city.title()}")
    for info_name, info in city_info.items():
        print(f"\t{info_name.title()}: {info}")