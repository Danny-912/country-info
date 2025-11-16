# country_info_cli.py

import requests
from datetime import datetime

# ----------------------------
# Static country data
# ----------------------------
countries = {
    "Nigeria": {
        "capital": "Abuja",
        "population": 223_804_632,
        "area_km2": 923_768,
        "language": "English",
        "currency": "Naira (NGN)",
        "timezones": ["UTC+01:00"],
        "calling_code": "+234",
        "internet_tld": ".ng",
        "airports": ["Murtala Muhammed International Airport", "Nnamdi Azikiwe International Airport"],
        "common_cities": ["Lagos", "Kano", "Ibadan", "Benin City"],
        "cultural_dos": ["Respect elders", "Greet people properly", "Dress modestly in rural areas"],
        "cultural_donts": ["Disrespect elders", "Show public anger", "Take photos without permission"]
    },
    "United States": {
        "capital": "Washington, D.C.",
        "population": 336_000_000,
        "area_km2": 9_525_067,
        "language": "English",
        "currency": "US Dollar (USD)",
        "timezones": ["UTC-05:00", "UTC-08:00"],
        "calling_code": "+1",
        "internet_tld": ".us",
        "airports": ["John F. Kennedy International Airport", "Los Angeles International Airport"],
        "common_cities": ["New York", "Los Angeles", "Chicago", "Houston"],
        "cultural_dos": ["Shake hands", "Respect personal space", "Be punctual"],
        "cultural_donts": ["Cut in line", "Ignore local laws", "Be loud in public"]
    },
    "Japan": {
        "capital": "Tokyo",
        "population": 125_800_000,
        "area_km2": 377_975,
        "language": "Japanese",
        "currency": "Yen (JPY)",
        "timezones": ["UTC+09:00"],
        "calling_code": "+81",
        "internet_tld": ".jp",
        "airports": ["Narita International Airport", "Haneda Airport"],
        "common_cities": ["Tokyo", "Osaka", "Kyoto", "Nagoya"],
        "cultural_dos": ["Bow when greeting", "Remove shoes indoors", "Be polite"],
        "cultural_donts": ["Talk loudly on trains", "Point at people", "Ignore etiquette rules"]
    },
    
    "United Kingdom": {
        "capital": "London",
        "population": 68_000_000,
        "area_km2": 242_495,
        "language": "English",
        "currency": "Pound Sterling (GBP)",
        "timezones": ["UTC+00:00"],
        "calling_code": "+44",
        "internet_tld": ".uk",
        "airports": ["Heathrow Airport", "Gatwick Airport"],
        "common_cities": ["London", "Manchester", "Birmingham", "Edinburgh"],
        "cultural_dos": ["Queue politely", "Respect personal space", "Use polite greetings"],
        "cultural_donts": ["Cut in line", "Be loud in public", "Disrespect traditions"]
    },
    "Canada": {
        "capital": "Ottawa",
        "population": 39_000_000,
        "area_km2": 9_984_670,
        "language": "English, French",
        "currency": "Canadian Dollar (CAD)",
        "timezones": ["UTC-03:30", "UTC-08:00"],
        "calling_code": "+1",
        "internet_tld": ".ca",
        "airports": ["Toronto Pearson International Airport", "Vancouver International Airport"],
        "common_cities": ["Toronto", "Vancouver", "Montreal", "Calgary"],
        "cultural_dos": ["Be polite", "Follow rules", "Respect diversity"],
        "cultural_donts": ["Ignore rules", "Interrupt people", "Disrespect local customs"]
    },
    "Germany": {
        "capital": "Berlin",
        "population": 83_000_000,
        "area_km2": 357_022,
        "language": "German",
        "currency": "Euro (EUR)",
        "timezones": ["UTC+01:00"],
        "calling_code": "+49",
        "internet_tld": ".de",
        "airports": ["Frankfurt Airport", "Munich Airport"],
        "common_cities": ["Berlin", "Munich", "Hamburg", "Cologne"],
        "cultural_dos": ["Be punctual", "Recycle waste", "Respect rules"],
        "cultural_donts": ["Be late", "Litter", "Break rules"]
    },
    "China": {
        "capital": "Beijing",
        "population": 1_411_000_000,
        "area_km2": 9_597_000,
        "language": "Mandarin",
        "currency": "Renminbi (CNY)",
        "timezones": ["UTC+08:00"],
        "calling_code": "+86",
        "internet_tld": ".cn",
        "airports": ["Beijing Capital International Airport", "Shanghai Pudong International Airport"],
        "common_cities": ["Beijing", "Shanghai", "Guangzhou", "Shenzhen"],
        "cultural_dos": ["Bowing slightly when greeting", "Respect elders", "Use polite gestures"],
        "cultural_donts": ["Point directly", "Raise voice in public", "Disrespect local customs"]
    },
    "New Zealand": {
        "capital": "Wellington",
        "population": 5_200_000,
        "area_km2": 268_021,
        "language": "English, Maori",
        "currency": "New Zealand Dollar (NZD)",
        "timezones": ["UTC+12:00"],
        "calling_code": "+64",
        "internet_tld": ".nz",
        "airports": ["Auckland Airport", "Wellington Airport"],
        "common_cities": ["Auckland", "Wellington", "Christchurch", "Hamilton"],
        "cultural_dos": ["Respect Maori culture", "Be friendly", "Follow local rules"],
        "cultural_donts": ["Disrespect indigenous culture", "Ignore local customs", "Be impolite"]
    },
}



# ----------------------------
# Functions
# ----------------------------

def display_country_info(user_input):
    # Normalize input to title case
    normalized_input = user_input.strip().title()
    
    # Check for aliases (optional, for short names like "uk")
    aliases = {
        "Uk": "United Kingdom",
        "Usa": "United States",
        "Us": "United States",
        "Nz": "New Zealand"
    }
    if normalized_input in aliases:
        normalized_input = aliases[normalized_input]

    country = countries.get(normalized_input)
    
    if not country:
        print(f"Sorry, we don't have data for {user_input}.")
        return

    print(f"\n--- {normalized_input} Info ---")
    for key, value in country.items():
        if isinstance(value, list):
            value = ', '.join(value)
        print(f"{key.replace('_', ' ').title()}: {value}")



def get_weather(city):
    api_key = "890f33d9eb0394c34e17a707e206113c"  
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    try:
        response = requests.get(url)
        data = response.json()
        if data.get("cod") != 200:
            print("Weather info unavailable. Please check city name or API key.")
            return
        weather = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        wind_speed = data["wind"]["speed"]
        print(f"\nWeather in {city}: {weather}, Temperature: {temp}°C, Wind Speed: {wind_speed} m/s")
    except Exception as e:
        print("Error fetching weather:", e)


def main():
    print("Welcome to the Country Info CLI App!")
    print("Available countries:", ', '.join(countries.keys()))

    country_name = input("Enter a country name: ").strip()
    display_country_info(country_name)

    city = input("Enter a city in this country to check weather (or leave blank to skip): ").strip()
    if city:
        get_weather(city)

    print("\nThank you for using the Country Info CLI App!")


# ----------------------------
# Run the app
# ----------------------------
if __name__ == "__main__":
    main()
