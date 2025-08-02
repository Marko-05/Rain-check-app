import requests
from twilio.rest import Client

#insert the API key from your openweather account
api_key = ""

#insert your account SID and the auth token from twilio's website
account_sid = ""
auth_token = ""

#insert your lattitude and longitude
parameters = {"lat": 0, "lon":0,"appid":api_key,"cnt":4}



resp = requests.get(url="https://api.openweathermap.org/data/2.5/forecast",params=parameters)
resp.raise_for_status()
data = resp.json()


for item in data["list"]:
    # checks if there will be rain based on the id provided (documentation: https://openweathermap.org/weather-conditions)
    if item["weather"][0]["id"] != 700:
        client = Client(account_sid, auth_token)
        message = client.messages.create(
            body="It will rain today. Bring an Umbrella. ☔",
            #insert your number provided by twilio and the number to which the message will be sent
            from_="",
            to="",
        )
        break
