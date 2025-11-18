import requests
#
# response = requests.get(url="http://api.open-notify.org/iss-now.json")
# print(response)

MY_LAT = 28.644800
MY_LONG = 77.216721

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted":0
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
print(data)
