import requests
from twilio.rest import Client



OWN_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = "7d32844cb8d2117feae78ac18be81fa9"
account_sid = "AC25f3ed968f8797079b1b9fb9855d8ee2"
auth_token = "ff90f84e18e855b04b1bca1c3e26eb7f"

parameters = {
    "lat": 23.129110,
    "lon": 113.264381,
    "appid": api_key,
    "cnt": 4,
}


response = requests.get(OWN_Endpoint, params=parameters)
response.raise_for_status()
data = response.json()
# print(data["list"][0]["weather"][0]["id"])

will_rain = False

for hour_data in data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today. Remember to bring an ☔️",
        from_="+15049003527",
        to="+2348134440601",
    )

    print(message.status)







#
# data_list = [(data["list"][0]["weather"][0]["id"]),
#              (data["list"][1]["weather"][0]["id"]),
#              (data["list"][2]["weather"][0]["id"]),
#              (data["list"][3]["weather"][0]["id"])]