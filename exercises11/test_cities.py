from city_functions import format_city

def test_city_country():
    formatted_city = format_city('santiago', 'chile')
    assert formatted_city == 'Santiago, Chile'

def test_city_country_population():
    formatted_city = format_city('santiago', 'chile', 5000000)
    assert formatted_city == 'Santiago, Chile - population 5000000'