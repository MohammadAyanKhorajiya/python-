# import requests

# def fetch_random_user_freeapi():
#     # 1. Base URL (domain) ko jodna
#     BASE_URL = "https://api.freeapi.app"

#     # 2. Correct path use karna
#     ENDPOINT = "/api/v1/users/user/random"
    
#     # 3. Poora (Complete) URL banana
#     full_url = f"{BASE_URL}{ENDPOINT}"

#     try:
#         # Request karna
#         response = requests.get(full_url)
        
#         # Status code check karna (jaise 200 OK hai ya nahi)
#         response.raise_for_status() 

#         # Data JSON format mein extract karna
#         data = response.json()
        
#         # Check karna ki data mein success status hai ya nahi
#         if data.get("success") and "data" in data:
#             # Data successfully fetch ho gaya hai
#             user_data = data["data"]
#             print("--- Random User Data Successfully Fetched ---")
#             print(f"Name: {user_data['name']}")
#             print(f"Email: {user_data['email']}")
#             print(f"Username: {user_data['username']}")
#             # Poora data return kar dena (optional)
#             return user_data
#         else:
#             print("API response indicates failure or missing data.")
#             print(data) # Agar koi error ho to print kar do
#             return None

#     except requests.exceptions.RequestException as e:
#         # Connection ya anya request related error ko handle karna
#         print(f"Error fetching data: {e}")
#         return None

# # Function ko call karna
# fetch_random_user_freeapi()


import requests

def fectch_random_user_freeapi():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        username = user_data["login"]["username"]
        country = user_data["location"]["country"]
        return username, country
    else:
        raise Exception("Failed to fetch user data")
    

def main():
    try:
        username, country = fectch_random_user_freeapi()
        print(f"Username: {username} \nCountry: {country}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()