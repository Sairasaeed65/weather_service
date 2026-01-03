import requests

url = "http://127.0.0.1:8000/calculate"

data = {
    "temperatures": [25, 30, 28, 35, 27]
}

response = requests.post(url, json=data)

print("Server Response:")
print(response.json())
