from meteoflow import WeatherClient, LocationCoords, ForecastOptions

TOKEN = "TOKEN"

client = WeatherClient(TOKEN)
options = ForecastOptions(days=2, units="metric", lang="en")
forecast = client.forecast_3hourly(LocationCoords(51.5072, -0.1275), options)
print(forecast)
