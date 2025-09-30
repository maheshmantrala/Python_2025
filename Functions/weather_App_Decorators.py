import requests
import time
def retry(max_attempts):
    def decorator(func):
        def wrappeer(*args,**kwargs):
            for attempt in range(1,max_attempts+1):
                try:
                    return func(*args,**kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    time.sleep(2)
                return "All attempts failed"
        return wrappeer

    return decorator

@retry(5)
def get_weather_data(city):
    API_key="7dd0da2d2c45c438d1d4689d9fd7b831"
    url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}"
    response=requests.get(url,timeout=5)
    data=response.json()
    if response.status_code!=200:
        raise Exception(data.get("message","Error fetching data"))
    temp=data["main"]["temp"]-273.15
    description=data["weather"][0]["description"]
    return f"Weather in {city}: {temp:.2f}°C, {description}"
print(get_weather_data("hyderabad"))  # Should succeed
print(get_weather_data("InvalidCity"))  # Should retry and eventually fail
  