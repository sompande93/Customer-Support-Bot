import requests
import json
import os

def send_data_to_api():
    file_path = "data/sample_data.json"
    if not os.path.exists(file_path):
        print("JSON file not found.")
        return

    with open(file_path, "r") as f:
        data = json.load(f)

    # Send to local API
    url = "http://localhost:8888/ingest"
    print(f"Sending {len(data)} items to {url}...")
    
    try:
        response = requests.post(url, json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    send_data_to_api()
