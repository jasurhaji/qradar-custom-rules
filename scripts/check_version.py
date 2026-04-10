import requests
import urllib3
urllib3.disable_warnings()

QRADAR_IP = "16.170.164.105"
TOKEN = "bff52a41-69e6-46f1-a439-a46eac092797"

HEADERS = {
    "SEC": TOKEN,
    "Version": "12.0",
    "Accept": "application/json"
}

url = f"https://{QRADAR_IP}/api/system/about"
response = requests.get(url, headers=HEADERS, verify=False)
print("Status:", response.status_code)
print("Response:", response.text)