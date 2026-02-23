from meteoflow import WeatherClient, LocationSlug

TOKEN = "TOKEN"

client = WeatherClient(TOKEN)
current = client.current(LocationSlug("united-kingdom-london"))
print(current)
