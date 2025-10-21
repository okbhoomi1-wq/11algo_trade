from src.api.shoonya_api_connector import ShoonyaConnector

api = ShoonyaConnector()  # Connects and logs in
profile = api.user_profile
print(f"Connected as: {profile['uname']}")
# Now use api for quotes, orders, etc.