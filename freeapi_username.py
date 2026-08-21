import requests
def fetch_randomuser_name():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data :
        userdata = data["data"]
        username = userdata["login"]["username"]
        country = userdata["location"]["country"]
        return username , country
    else:
        raise Exception("Failed to fetch data ..")
def main():
     try :
            username,country = fetch_randomuser_name()
            print(f"Username : {username} \n Country : {country}")
     except Exception as e : 
            print(str(e))
if __name__ == "__main__" :
        main()