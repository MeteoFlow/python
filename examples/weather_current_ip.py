from meteoflow import WeatherClient, LocationIP

TOKEN = "TOKEN"

client = WeatherClient(TOKEN)
current = client.current(LocationIP("8.8.8.8"))
print(current)
