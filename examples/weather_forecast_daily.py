from meteoflow import WeatherClient, LocationIP, ForecastOptions

TOKEN = "TOKEN"

client = WeatherClient(TOKEN)
options = ForecastOptions(days=5, units="metric", lang="en")
forecast = client.forecast_daily(LocationIP("8.8.8.8"), options)
print(forecast)
