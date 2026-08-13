import httpx


def connect(address, timeout):

    try:
        response = httpx.get(address, timeout=timeout)
        response.raise_for_status()
        return response
    except httpx.ConnectError:
        print("Could not connect to the server")
        return None
    except httpx.TimeoutException:
        print("Connection Timed out")
        return None
    except httpx.HTTPStatusError as err:
        print(f"HTTP error {err.response.status_code}")
        return None


response = connect("http://127.0.0.1:8001/", 10.0)

if response is not None:
    print(response.status_code)
    print(response.json())
