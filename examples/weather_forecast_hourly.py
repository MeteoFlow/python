from meteoflow import WeatherClient, LocationSlug, ForecastOptions

TOKEN = "TOKEN"

client = WeatherClient(TOKEN)
options = ForecastOptions(days=1, units="metric", lang="en")
forecast = client.forecast_hourly(LocationSlug("united-kingdom-london"), options)
print(forecast)
