import requests
from datetime import datetime
import os

APP_ID = os.environ.get("ID")
API_KEY = os.environ.get("EXERCISE_ID")

USER_NAME = os.environ.get("USER_NAME")
PASS_WORD = os.environ.get("PASS_WORD")

GENDER = "male"
WEIGHT = 65
HEIGHT = 175
AGE =  21

exercise_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
SHEETY_API_ENDPOINT = os.environ.get("SHEET_API")

question_text = input("Tell me which exercises you did: ")

headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY
}

parameters = {
    "query": question_text,
    "gender": GENDER,
    "weight_kg": WEIGHT,
    "height_cm": HEIGHT,
    "age": AGE,

}


response = requests.post(url=exercise_endpoint, json=parameters, headers=headers)
result = response.json()
print(result)

today = datetime.now()
formatted_date = today.strftime("%d/%m/%y")
formatted_time = today.strftime("%X")
print(formatted_date)
print(formatted_time)



for exercise in result["exercises"]:
    sheet_inputs = {
        "workout" : {
            "date": formatted_date,
            "time": formatted_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"],

        }
    }

    sheet_response =requests.post(SHEETY_API_ENDPOINT, json=sheet_inputs, auth=(USER_NAME, PASS_WORD))
    print(sheet_response.text)

