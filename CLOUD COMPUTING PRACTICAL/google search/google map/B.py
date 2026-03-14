import response
API_KEY=open("API_KEY.txt").read()
SEARCH_ENGINE_ID=open("SEARCH_ENGINE_ID").read()
search_query="cat"
url="https://www.googleapis.com/customsearch/v1"
params={
    "key":API_KEY,
    "cx":SEARCH_ENGINE_ID,
    "q":search_query
}
response=requests.get(url,params=params)
results=response.json()["items"]
for item in results:
    print(item["title"])

