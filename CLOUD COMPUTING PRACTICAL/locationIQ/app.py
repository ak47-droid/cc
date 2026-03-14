import requests
def get_geoloaction(api_key, search_string):
    base_url = "https://eu1.locationiq.com/v1/search.php"
    params = {"key": api_key, "q": search_string, "format": "json"}
    response = requests.get(base_url, params=params)
    data = response.json()
    if data:
        lat = data[0]["lat"]
        lon = data[0]["lon"]
        display_name=data[0]["display_name"]
        return {"lat": lat, "lon": lon,"display_name":display_name}   # return dict
    else:
        return None

api_key = "pk.9e0dfe120906fec9fad92742eee59633"
search_string = input("Enter the location name: ")
result = get_geoloaction(api_key, search_string)
if result:
    print("Output:")
    for key, value in result.items():
        print(f"{key}: {value}")
