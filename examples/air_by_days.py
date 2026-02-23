from meteoflow import AirQualityClient, LocationCoords, ForecastOptions

TOKEN = "TOKEN"

client = AirQualityClient(TOKEN)
options = ForecastOptions(days=3, units="metric", lang="en")
air = client.by_days(LocationCoords(51.5072, -0.1275), options)
print(air)
