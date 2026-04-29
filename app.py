import requests

try:
    url = "https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.23&current_weather=true"
    
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("Temperature:", data['current_weather']['temperature'])
    else:
        print("API Error:", response.status_code)

except Exception as e:
    print("Error:", e)