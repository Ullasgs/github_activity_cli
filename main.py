import requests
import json

username = ""
inp = []

#Take username and send request to url

while True:
    inp = input().split()
    if len(inp)!=2: 
        print("Two arguments needed, try again with the format:\n github-activity <username>")
        continue
    else :
        break
username = inp[1]
response = requests.get(f"https://api.github.com/users/{username}/events")
print(response.status_code)
data = response.json()

#store results (only latest)
with open(f"data/{username}.json", "w") as file:
    json.dump(data, file, indent=4)
    
#print output
