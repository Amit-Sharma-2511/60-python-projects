import urllib.request

def get_weather(city):
    # Using a free service wttr.in
    try:
        url = f"https://wttr.in/{city}?format=%C+%t"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            weather = response.read().decode('utf-8')
            print(f"Weather in {city}: {weather.strip()}")
    except Exception as e:
        print("Failed to get weather data.")

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
