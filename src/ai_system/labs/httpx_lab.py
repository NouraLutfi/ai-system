import httpx

response = httpx.get("https://dummyjson.com/products/1")


print(f"status_code ---- {response.status_code}")
print(f"url ---- {response.url}")
print(f"headers ----- {response.headers}")
print(f"text ----- {response.json()}")
