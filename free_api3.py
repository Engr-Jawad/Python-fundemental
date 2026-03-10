import requests
def get_random_jokes():
    url="https://api.freeapi.app/api/v1/public/randomjokes/joke/random"
    response=requests.get(url)
    rand_jokes=response.json()
    if rand_jokes.get("success") and "data" in rand_jokes:
        rand=rand_jokes["data"]
        con=rand["content"]
        joke_id=rand["id"]
        return con,joke_id
    else:
        raise Exception ("random joke fetched successfully")
    
def main():
        try:
            con,joke_id=get_random_jokes()
            print(f"content : {con}\nid : {joke_id}")
        except Exception as e:
            print(f"ereror {str(e)}")
if __name__=="__main__":
    main()
