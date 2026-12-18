import requests 


def get_data_from_api():
    url = "https://openlibrary.org/search.json"
    response = requests.get(url, params={"q": "English"})
    
    if response.status_code == 200:
        data=response.json()
        attr=[key for key in data["docs"][0].keys()]
        return {"books_info": data["docs"], "attributes": attr}
    else:
        return {"error": "Failed to retrieve data", "status_code": response.status_code}
    
    
def main():
    data = get_data_from_api()
    if "error" in data:
        print(data["error"])
        print("Status Code:", data["status_code"])
    else:
        print("Data retrieved successfully!")
        print(list(data["books_info"][0].values()))

if __name__ == "__main__":
    main()