from meteoflow import GeographyClient

TOKEN = "TOKEN"

client = GeographyClient(TOKEN)
results = client.search("London", limit=3)
print(results)
