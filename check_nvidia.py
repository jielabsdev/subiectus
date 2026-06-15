import requests
api_key = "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"
headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
url = "https://integrate.api.nvidia.com/v1/models"
response = requests.get(url, headers=headers)
print(f"Status Code: {response.status_code}")
print(f"Response: {response.text}")