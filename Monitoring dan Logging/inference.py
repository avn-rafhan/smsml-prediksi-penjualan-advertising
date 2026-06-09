import requests

url = "http://127.0.0.1:5005/invocations"

# Contoh melakukan prediksi
payload = {
    "dataframe_split": {
        "columns": ["TV", "Radio", "Newspaper"],
        "data": [
            [34.0, 12.21, 8.91],
            [191, 45.11, 25.26]
        ]
    }
}

response = requests.post(url, json=payload)
print(response.status_code)
print(response.json())