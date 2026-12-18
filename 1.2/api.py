import requests

def get_data_from_api():
    try:
        url="https://catalystprogrammers.in/dummy_api/get-students"
        response=requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching API data: {e}")
        return {"error": str(e)}
    
