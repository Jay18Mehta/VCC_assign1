import urllib.request
import json

VM1_IP = "10.0.2.5"
URL = f"http://{VM1_IP}:8000"

try:
    print(f"Sending request at {URL}")

    with urllib.request.urlopen(URL) as response:
        load = response.read().decode("utf-8")
        json_load = json.loads(load)

        print("Response received...")
        print("Status Code:", response.getcode())
        print("Received:", json.dumps(json_load, indent=4))

except Exception as e:
    print("Error:", e)
