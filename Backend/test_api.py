import requests

response = requests.post(
    "http://127.0.0.1:5000/simulate",
    json={
        "speed": 20,
        "angle": 45,
        "height": 1
    }
)

print(response.json())
