from meteoflow import WeatherClient, LocationCoords

TOKEN = "TOKEN"

client = WeatherClient(TOKEN)
current = client.current(LocationCoords(51.5072, -0.1275))
print(current)
