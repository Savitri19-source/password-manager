import getpass
import json
from pathlib import Path

CREDENTIALS_FILE = Path(__file__).resolve().parent/"credentials.json"

def load_credentials():
  if not CREDENTIALS_FILE.exists():
    return []
  
  try:
   with CREDENTIALS_FILE.open("r",encoding="utf-8") as file:
    credentials = json.load(file)
    
  except json.JSONDecodeError as error:
    raise ValueError(
      "credentials.json is corrupted.No changes were saved."
    ) from error  
    
  if not isinstance(credentials,list):
          raise ValueError(
            "Credentials file must contain a JSON list."
          )
          
  required_fields = {"website","username","password"}
    
  for item in credentials:
      if (
        not isinstance(item,dict)
        or not
        required_fields.issubset(item.keys())
        or not all(
          isinstance(item[field],str)
          for field in required_fields
        )
      ):
        raise ValueError(
          "A credentials entry  has an invalid format. "
          "No changes were made."
        )
        
  return credentials
                                                                                                     
def save_credentials(credentials):
  with CREDENTIALS_FILE.open("w",encoding="utf-8") as file:
    json.dump(credentials,file,indent=4)
    
def add_credentials():
  website = input("Enter website/app name: ").strip()
  username = input("Enter username: ").strip()
  password = getpass.getpass("Enter password: ").strip()
      
  if not website or not username or not password:
      print("All the fields are required!")
      return 
    
  try:
       credentials = load_credentials()
  except ValueError as error:
           print(error)
           return
         
  for item in credentials:
    if (
      item["website"].strip().casefold()==website.casefold()
       and item["username"].strip().casefold()==username.casefold()
    ):
      print("Credentials  already exists!Not saved.")
      return
    
    new_credential = {
                             "website":website,
                             "username":username,
                             "password":password
                            }
    credentials.append(new_credential)
    
    try:
      save_credentials(credentials)
    except OSError as error:
      print("Could not save credentials:{ error }")
      return
    
    print("Credential saved successfully")
    
def view_credentials():
  try:
    credentials = load_credentials()
  except ValueError as error:
    print(error)
    return
  
  if not credentials:
    print("No crdentials saved yet.")
    return
  
  print(f"Loaded credentials:{len(credentials)}")
  
  for item in credentials:
    print("Website:",item["website"])
    print("Username:",item["username"])
    print("-"*15)
    
def search_credentials():
  search_item = input("Enter website/app name to  search: ").strip()
  
  if not search_item:
    print("Search item cannot be empty.")
    return
  
  try:
    credentials = load_credentials()
  except ValueError as error:
    print(error)
    return
  
  found = False
  
  for item in credentials:
    if search_item.casefold() in item["website"].casefold():
      print("Website:",item["website"])
      print("Username:",item["username"])
      print("-"*15)
      found = True
      
  if not found:
    print("No matching credentials found.")
              
    
def main(): 
 while True:
    
  print("---VaultLite---")
  print("1.Add a credential")
  print("2.View credentials")
  print("3.Search Credentials")
  print("4.Exit")
  print("="*20)

  choice = input("Enter your choice: ")
  print("you selected:",choice)
  if choice == "1":
    add_credentials()
  elif choice == "2":
    view_credentials()
              
  elif choice == "3":
    search_credentials()
  elif choice == "4":
    print("Goodbye!")
    break
  else:
    print("Invalid choice! please enter between 1 to 4")
    
if __name__ =="__main__":
  main()