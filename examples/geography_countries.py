from meteoflow import GeographyClient

TOKEN = "TOKEN"

client = GeographyClient(TOKEN)
countries = client.countries()
print(countries)
