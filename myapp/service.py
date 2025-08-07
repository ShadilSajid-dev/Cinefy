"""import requests
from django.conf import settings
def fetch_movie_data(title):
    url = settings.OMDB_API_URL
    params = {
        'apikey': settings.OMDB_API_KEY, 
        't': title 
    }
    try:
        response = requests.get(url, params=params)
        print(f"Request URL: {response.url}") 
        if response.status_code == 200:
            return response.json()  
        else:
            return {'error': f'Failed to fetch data: {response.status_code}'}
    except Exception as e:
        return {'error': str(e)} 
if __name__ == "__main__":
    title = input("Enter the movie title: ") 
    result = fetch_movie_data(title)
    print(result)"""