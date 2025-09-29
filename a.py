import json

f = open("o`n.json")


natija = json.load(f)
son = (input("kontaktdan kim kerak:"))

for i in natija:
    if i["name"] == son:
        print(i["name"], i["number"])