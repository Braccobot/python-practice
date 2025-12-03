def describe_city(city, country = 'Italy'):
    print(f"{city.title()} is in {country.title()}")
describe_city('rome')
describe_city('milan')
describe_city('NY', 'the USA')