import sys

username = ""
inp = []

while True:
    inp = input().split()
    if len(inp)!=2: 
        print("Two arguments needed, try again with the format:\n github-activity <username>")
        continue
    else :
        break

for i in inp:
    print(i)
    