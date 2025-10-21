import sys
from pathlib import Path

import pyotp
from NorenRestApiPy.NorenApi import NorenApi
from src.utils.helpers import load_yaml

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

class ShoonyaConnector(NorenApi):
    def __init__(self):
        super().__init__(
            host='https://api.shoonya.com/NorenWClientTP/',
            websocket='wss://api.shoonya.com/NorenWSTP/'
        )
        self._user_profile = None
        creds = load_yaml('config/credentials.yaml')
        otp = pyotp.TOTP(creds['totp_token']).now()
        login_result = self.login(
            userid=creds['user'],
            password=creds['password'],
            twoFA=otp,
            vendor_code=creds['vendor_code'],
            api_secret=creds['api_secret'],
            imei=creds['imei']
        )
        if login_result.get('stat') != 'Ok':
            raise ValueError(f"Login failed: {login_result}")
        self._user_profile = {
            'uname': login_result.get('uname', 'Unknown'),
            'email': login_result.get('email', 'Unknown'),
            'uid': login_result.get('uid', 'Unknown'),  # Client ID
            'susertoken': login_result.get('susertoken', 'Unknown')
        }
        print(f"Connected! Client ID: {self._user_profile['uid']}")

    @property
    def user_profile(self):
        if self._user_profile is None:
            raise ValueError("Not logged in.")
        return self._user_profile

if __name__ == "__main__":
    ShoonyaConnector()  # Instantiates and prints Client ID on connect