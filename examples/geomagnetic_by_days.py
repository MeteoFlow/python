from meteoflow import GeomagneticClient, LocationSlug

TOKEN = "TOKEN"

client = GeomagneticClient(TOKEN)
geo = client.by_days(LocationSlug("united-kingdom-london"))
print(geo)
