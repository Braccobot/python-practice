def format_city(city, country, population=None):
    formatted = f"{city}, {country}".title()
    if population:
        formatted += f" - population {population}"
    return formatted
