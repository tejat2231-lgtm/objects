import webbrowser
import urllib.parse

query = "DevOps tutorial"
encoded_query = urllib.parse.quote(query)

url = f"https://www.youtube.com/results?search_query={encoded_query}"
webbrowser.open(url)
