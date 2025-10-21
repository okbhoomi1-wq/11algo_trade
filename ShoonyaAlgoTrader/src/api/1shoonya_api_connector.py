"""
Shoonya API Connector
"""
import logging
import os
import sys
from pathlib import Path

# Dynamically add project root to Python path (handles running from src/api/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent  # src/api/ -> src/ -> root
sys.path.insert(0, str(PROJECT_ROOT))

print(f"DEBUG: Project root: {PROJECT_ROOT}")
print(f"DEBUG: Current working dir: {os.getcwd()}")

import pyotp
from NorenRestApiPy.NorenApi import NorenApi

# Try importing load_yaml
try:
    from src.utils.helpers import load_yaml

    print("DEBUG: load_yaml imported successfully")
except ImportError as e:
    print(f"ERROR: Failed to import load_yaml: {e}")
    sys.exit(1)

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')


class ShoonyaConnector(NorenApi):
    def __init__(self):
        print("DEBUG: Initializing ShoonyaConnector...")
        # Pass required host and websocket args to parent constructor
        super().__init__(
            host='https://api.shoonya.com/NorenWClientTP/',
            websocket='wss://api.shoonya.com/NorenWSTP/'
        )
        self._user_profile = None  # Store profile from login
        try:
            print("DEBUG: Loading credentials...")
            creds = load_yaml('config/credentials.yaml')
            print(f"DEBUG: Loaded creds keys: {list(creds.keys())}")

            print("DEBUG: Generating OTP...")
            otp = pyotp.TOTP(creds['totp_token']).now()
            print(f"DEBUG: Generated OTP: {otp[-2:]}*** (last 2 digits for security)")

            print("DEBUG: Attempting login...")
            login_result = self.login(
                userid=creds['user'],
                password=creds['password'],
                twoFA=otp,
                vendor_code=creds['vendor_code'],
                api_secret=creds['api_secret'],
                imei=creds['imei']
            )
            print(f"DEBUG: Raw login result: {login_result}")

            if login_result.get('stat') == 'Ok':
                logging.info("Shoonya login successful!")
                self._user_profile = {
                    'uname': login_result.get('uname', 'Unknown'),
                    'email': login_result.get('email', 'Unknown'),
                    'uid': login_result.get('uid', 'Unknown'),
                    'susertoken': login_result.get('susertoken', 'Unknown')
                }
                print(f"Login successful: {self._user_profile['uname']} ({self._user_profile['email']})")
            else:
                raise ValueError(f"Login failed: {login_result}")
        except FileNotFoundError as e:
            print(f"ERROR: {e}")
            logging.error(f"credentials.yaml not found in config/. Create it with your Shoonya creds.")
            raise
        except KeyError as e:
            print(f"ERROR: Missing key in credentials.yaml: {e}")
            logging.error(f"Check your YAML keys.")
            raise
        except Exception as e:
            print(f"ERROR: Login error: {e}")
            logging.error(f"Login error: {e}")
            raise

    @property
    def user_profile(self):
        """Get user profile from login result."""
        if self._user_profile is None:
            raise ValueError("Not logged in. Call login first.")
        return self._user_profile


# Example usage
if __name__ == "__main__":
    print("DEBUG: Running as main...")
    try:
        api = ShoonyaConnector()
        print("API object created successfully!")
        # Print user details from login
        profile = api.user_profile
        print(f"Logged in as: {profile['uname']} (UID: {profile['uid']})")

        # Test: Fetch Nifty quote to confirm session works
        print("\nDEBUG: Testing API - Fetching Nifty quote...")
        nifty_quote = api.get_quotes(exchange='NSE', token='26000')
        if nifty_quote.get('stat') == 'Ok':
            print(f"Nifty LTP: {nifty_quote.get('lp', 'N/A')}")
            print(f"Nifty High: {nifty_quote.get('h', 'N/A')}")
        else:
            print(f"Quote failed: {nifty_quote}")

    except Exception as e:
        print(f"Failed to create connector: {e}")
        import traceback

        traceback.print_exc()  # Full stack trace