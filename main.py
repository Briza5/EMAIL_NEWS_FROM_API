import requests # A simple HTTP request library

api_key = "e9d21caa05574a5d81592b4d493b343c" # my API key
url = "https://newsapi.org/v2/everything?q=tesla&"\
    "from=2025-07-10&sortBy=publishedAt&apiKey="\
        "e9d21caa05574a5d81592b4d493b343c"

"""This script fetches the latest news articles about Tesla from the NewsAPI.
It uses the requests library to make an HTTP GET request to the NewsAPI endpoint.
The response is expected to be in JSON format, which is then parsed to extract and print the titles of the articles.
"""
headers = {"User-Agent": "Mozilla/5.0"} # Setting a user-agent to mimic a browser request
request = requests.get(url, headers=headers) # Fetching the content of the URL
#content = request.text # Getting the text content of the response
content = request.json() # Parsing the response as JSON
# Accessing the articles from the JSON response
for article in content["articles"]:
    print(article["title"])
    print(article["description"])
