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
    print(f"\nRecent actions from {username}: ")
    for event in data:
        type = event["type"]
        if type == "CommitCommentEvent":
            print(f"{event["payload"]["action"].capitalize()}" + " a " + "commit"+ " in "+ f"{event["repo"]["name"]}.")
        elif type == "CreateEvent":
            print(f"Created a " + f"{event["payload"]["ref_type"]}" + f", {event["payload"]["ref"]} in {event["repo"]["name"]}.")
        elif type == "DeleteEvent":
            print(f"Deleted a " + f"{event["payload"]["ref_type"]}" + f", {event["payload"]["ref"]} in {event["repo"]["name"]}.")
        elif type == "DiscussionEvent":
            print(f"{event["payload"]["action"].capitalize()} a discussion in {event["repo"]["name"]}.")
        elif type == "ForkEvent":
            print(f"{event["payload"]["action"].capitalize()} {event["payload"]["forkee"]} in {event["repo"]["name"]}.")
        elif type == "GollumEvent":
            print(f"Updated a wiki in {event["repo"]["name"]}")
        elif type == "IssueCommentEvent":
            print(f"{event["payload"]["action"].capitalize()}" + " an issue comment" + " in "+ f"{event["repo"]["name"]}.")
        elif type == "IssuesEvent":
            print(f"{event["payload"]["action"].capitalize()}" + " an issue" + " in "+ f"{event["repo"]["name"]}.")
        elif type == "MemberEvent":
            print(f"{event["payload"]["action"].capitalize()}" + f" the member {event["payload"]["member"]}" + " in "+ f"{event["repo"]["name"]}.")
        elif type == "PublicEvent":
            print(f"Made {event["repo"]["name"]} public.")
        elif type == "PullRequestEvent":
            print(f"{event["payload"]["action"].capitalize()}" + " a " + "pull request"+ " in "+ f"{event["repo"]["name"]}.")
        elif type == "PullRequestReviewEvent": 
            print(f"{event["payload"]["action"].capitalize()}" + " a " + "pull request review "+ " in "+ f"{event["repo"]["name"]}.")
        elif type ==  "PullRequestReviewCommentEvent":
            print(f"{event["payload"]["action"].capitalize()} a pull request comment in {event["repo"]["name"]}.")
        elif type == "PushEvent":
            print(f"Pushed commits in {event["repo"]["name"]}.")
        elif type == "ReleaseEvent": 
            print(f"{event["payload"]["action"].capitalize()} a release in {event["repo"]["name"]}.")
        elif type == "WatchEvent":
            print(f"{event["payload"]["action"].capitalize()} a watch in {event["repo"]["name"]}.")


        


