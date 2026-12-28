import requests
import json


username = ""
ans = inp = []

#Take username and send request to url

while True:
    inp = input().split()
    if len(inp)!=2 or inp[0] != "github-activity":
        print("Wrong inputs passed, try again with the format:\n github-activity <username>")
        continue
    else :
        break

username = inp[1]
final_response = []
response = requests.get(f"https://api.github.com/users/{username}/events")
if response.status_code == 404:
    print("Error: User not found, try again with a different username")
    exit(0)
elif response.status_code != 200:
    print("Error fetching user details")
data = response.json()



#store results (only latest)
with open(f"data/{username}.json", "w") as file:
    json.dump(data, file, indent=4)
    #print output
    print(f"Recent actions from {username}: ")
    for event in data:
        type = event["type"]
        print(f"{event["payload"]["action"].capitalize()}" + " " + f"{type}"+ " in "+ f"{event["repo"]["name"]}")