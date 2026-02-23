from meteoflow import GeographyClient

TOKEN = "TOKEN"

client = GeographyClient(TOKEN)
cities = client.cities_by_country("GB")
print(cities)
