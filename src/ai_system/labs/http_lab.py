import requests

response = requests.get("https://dummyjson.com/products/1", timeout=10)


print(f"status_code ---- {response.status_code}")
print(f"reason ----- {response.reason}")
print(f"url ---- {response.url}")
print(f"headers ----- {response.headers}")
print(f"text ----- {type(response.text)}")
