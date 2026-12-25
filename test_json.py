import json

credentials = [
    {
    "website":"example.com",
    "username":"demo_user"
},
    {
        "website":"github.com",
        "username":"coder1234"
    }
               ]

with open("test_credentials.json","r",encoding="utf-8") as file:
    credentials = json.load(file)
    
print(credentials)
print(type(credentials))