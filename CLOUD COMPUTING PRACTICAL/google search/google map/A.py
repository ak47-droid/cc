import requests
import webbrowser
API_KEY=open("").read().strip()
SEARCH_ENGINE_ID=open("").read().strip()
inp=input("Enter your search: ")
search_query=inp
url="https://www.googleapis.com/customsearch/v1"
params={
    "key":API_KEY,
    "cx":SEARCH_ENGINE_ID,
    "q":search_query
}
response=requests.get(url,params=params)
if response.status_code==200:
    results=response.json()
    if "items" in results and len(results["items"])>0:
        first_link=results["items"][0]["link"]
        webbrowser.open(first_link)
    else:
        print("No results found.")
else:
    print(f"Error: {response.status_code}")
