import requests # A simple HTTP request library
import send_email # Importing the send_email module we created earlier

topic = "amd"
api_key = "e9d21caa05574a5d81592b4d493b343c" # my API key
url = "https://newsapi.org/v2/everything?"\
       f"q={topic}&"\
       "from=2025-07-28&"\
       "sortBy=publishedAt&"\
       "apiKey=e9d21caa05574a5d81592b4d493b343c&"\
       "language=en" 

"""This script fetches the latest news articles about Tesla from the NewsAPI.
It uses the requests library to make an HTTP GET request to the NewsAPI endpoint.
The response is expected to be in JSON format, which is then parsed to extract and print the titles of the articles.
"""
headers = {"User-Agent": "Mozilla/5.0"} # Setting a user-agent to mimic a browser request
request = requests.get(url, headers=headers) # Fetching the content of the URL
#content = request.text # Getting the text content of the response
content = request.json() # Parsing the response as JSON
# Accessing the articles from the JSON response
message = "Subject: Today's news" + "\n"
for article in content["articles"][:20]:
    if article["title"] is not None and article["description"] is not None:
        message = message + article["title"] + "\n" \
            + str(article["description"]) + "\n" \
            + article["url"] + 2*"\n"

message = message.encode('utf-8') # Encoding the message to UTF-8 to handle special characters    

#print(message) # Printing the titles of the articles
send_email.send_email(message)
