import requests

def get_coordinates(city_name):
    url = f"https://geocode.maps.co/search?q={city_name}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data:
            return data[0]["lat"], data[0]["lon"]
    return None, None