import requests

def get_user(user_id):
    try:
        response = requests.get(
            f"https://jsonplaceholder.typicode.com/users/{user_id}",
            timeout=5
        )
        response.raise_for_status()
        user = response.json()
        
        print(f"Name: {user['name']}")
        print(f"Email: {user['email']}")
        print(f"City: {user['address']['city']}")

    except requests.exceptions.Timeout:
        print(f"Error: Request timed out for User ID {user_id}. Server took too long to respond.")

    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 404:
            print(f"Error: User with ID {user_id} not found (404).")
        else:
            print(f"HTTP Error occurred: {http_err}")

    except requests.exceptions.RequestException as req_err:
        # অন্যান্য সকল Requests ভিত্তিক এরর হ্যান্ডেল করার জন্য (যেমন: ConnectionError)
        print(f"An unexpected request error occurred: {req_err}")

get_user(1)
print("-" * 30)
get_user(999)   # Invalid ID test