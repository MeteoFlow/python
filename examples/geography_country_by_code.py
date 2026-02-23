from meteoflow import GeographyClient

TOKEN = "TOKEN"

client = GeographyClient(TOKEN)
country = client.country_by_code("GB")
print(country)
