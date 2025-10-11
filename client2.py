import requests
import json

# RPC Server URL
url = "http://localhost:8080"

# Initialize vector clock for client1
vector_clock = {"c1": 0, "c2": 0}

def send_request(endpoint, x, y):
    global vector_clock

    # Increment this client's own clock
    vector_clock["c2"] += 1

    # Prepare payload
    payload = {
        "x": x,
        "y": y,
        "vector_clock": vector_clock
    }

    try:
        response = requests.post(f"{url}/{endpoint}", json=payload, timeout=2)
        response.raise_for_status()
        data = response.json()

        # Handle valid server response
        if "vector_clock" in data:
            vector_clock.update(data["vector_clock"])
            print(f"[Client2] {endpoint}({x}, {y}) = {data['result']} | Updated Clock: {json.dumps(vector_clock)}")
        else:
            print(f"[Client2] Unexpected response (missing vector_clock): {data}")

    except requests.Timeout:
        print("[Client2] Request timed out")
    except requests.exceptions.RequestException as e:
        print("[Client2] Request failed:", e)
    except Exception as e:
        print("[Client1] Error:", e)

# --- Test the RPC calls ---
if __name__ == "__main__":
    send_request("add", 12, 3)
    send_request("multiply", 4, 15)
