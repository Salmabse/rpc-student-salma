# client.py
import os
import requests

# Host (defaults to localhost). In Docker you'd set SERVER_HOST=server
SERVER_HOST = os.getenv("SERVER_HOST", "localhost")
BASE_URL = f"http://{SERVER_HOST}:8080"
TIMEOUT_SECONDS = 2  # 2 second timeout requirement

def call(endpoint, x, y):
    url = f"{BASE_URL}/{endpoint}"
    payload = {"x": x, "y": y}
    try:
        resp = requests.post(url, json=payload, timeout=TIMEOUT_SECONDS)
        resp.raise_for_status()
        data = resp.json()
        return data.get("result")
    except requests.exceptions.Timeout:
        print("Request timed out")
        return None
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return None

def main():
    print("Welcome to RPC Client")
    while True:
        print("\nChoose operation:")
        print("1. Add")
        print("2. Multiply")
        print("3. Exit")
        choice = input("Enter choice (1/2/3): ").strip()

        if choice == "3":
            print("Exiting client.")
            break
        elif choice not in ["1", "2"]:
            print("Invalid choice, try again.")
            continue

        try:
            x = float(input("Enter value for x: "))
            y = float(input("Enter value for y: "))
        except ValueError:
            print("Invalid input. Please enter numbers.")
            continue

        if choice == "1":
            result = call("add", x, y)
            if result is not None:
                print(f"add({x}, {y}) = {result}")
        else:
            result = call("multiply", x, y)
            if result is not None:
                print(f"multiply({x}, {y}) = {result}")

if __name__ == "__main__":
    main()
