import requests 
def fetch_dog():
    url = "https://api.freeapi.app/api/v1/public/dogs/dog/random"
    user_name = requests.get(url)
    data = user_name.json()

    if data["success"] and data["data"] and "message" in data :
        work = data["data"]["breed_group"]
        height = data["data"]["height"]["imperial"]
        image = data["data"]["image"]["url"]
        message = data["message"]
        return work,height,image,message
    else :
        raise  Exception("Don't Fetch data .. ")
def remain():
    try:
        work,height,image,message = fetch_dog()
        print(f"Work = {work} \n Height = {height} \n Image = {image} \n Message = {message}")
    except Exception as e :
        print(str(e))

if __name__ == "__main__" :
    remain()