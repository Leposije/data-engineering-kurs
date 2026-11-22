import requests


# 1. Informacije o svemirskoj stanici
def get_space_station() -> dict:
    url = "http://api.open-notify.org/iss-now.json"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    position = data["iss_position"]

    return {
        "latitude": float(position["latitude"]),
        "longitude": float(position["longitude"])
    }



print(get_space_station())
# {'latitude': 38.6835, 'longitude': 139.7398}




# 2. Pretraga univerziteta
def get_universities(country: str) -> list:
    url = "http://universities.hipolabs.com/search"

    params = {"country": country}

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    return [university["name"] for university in data]


print(get_universities("Serbia"))
# ['University of Fine Arts Belgrade', 'University of Belgrade', 'European University',
#  'University of Kragujevac', 'Megatrend University of Applied Sciences', 
# 'Metropolitan University', 'University of Nis', 'Drzavni Univerzitet u Novom Pazaru',
#  'University of Priština', 'Privredna Akademija (Business Academy)', 
# 'Singidunum University', 'International University of Novi Pazar',
#  'University of Novi Sad']





# 3. Informacije o kursu valuta
def get_exchange_rate(base: str, target: str) -> float:
    url = "https://api.frankfurter.dev/v1/latest"

    params = {"base": base, "symbols": target}

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    return float(data["rates"][target])


    print(get_exchange_rate("EUR", "RSD"))

    #requests.exceptions.HTTPError: 404 Client Error:
    # Not Found for url: https://api.frankfurter.dev/v1/latest?base=EUR&symbols=RSD
