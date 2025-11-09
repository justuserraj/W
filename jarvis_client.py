import requests
import json

# The IP address of your Windows Host (the VirtualBox NAT Gateway IP)
API_URL = "http://10.0.2.2:8000/command"

def send_command(query):
    """Sends a command query to the JARVIS API and prints the response."""
    
    # 1. Define the JSON payload
    payload = {
        "query": query
    }
    
    # 2. Define the headers for the POST request
    headers = {
        "Content-Type": "application/json"
    }

    print(f"\nSending query: '{query}'")
    
    try:
        # 3. Send the POST request
        response = requests.post(API_URL, headers=headers, data=json.dumps(payload))
        
        # 4. Check if the request was successful
        if response.status_code == 200:
            print("-" * 30)
            print("✅ API Response Received:")
            # Pretty-print the JSON response
            print(json.dumps(response.json(), indent=4))
            print("-" * 30)
        else:
            print(f"❌ API Error: Status Code {response.status_code}")
            print("Response:", response.text)
            
    except requests.exceptions.ConnectionError:
        print("\n❌ Connection Failed.")
        print("Ensure the JARVIS API server is running on the Windows Host and accessible at 10.0.2.2:8000.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    # Ensure the JARVIS server is running on the Windows Host before testing!
    print("--- JARVIS API Client Started ---")
    while True:
        try:
            user_input = input("Enter command (or 'quit' to exit): ").strip()
            if user_input.lower() == 'quit':
                break
            if user_input:
                send_command(user_input)
        except EOFError: # Handles CTRL+D
            break
        except KeyboardInterrupt: # Handles CTRL+C
            break

    print("Client shut down.")