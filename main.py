import requests

try:
    # استخدم رابط الـ API الخاص بروبيكا أو موقعهم الرسمي
    response = requests.get("https://botapi.rubika.ir", timeout=10)
    print(f"Status Code: {response.status_code}")
except Exception as e:
    print(f"Connection Failed: {e}")
