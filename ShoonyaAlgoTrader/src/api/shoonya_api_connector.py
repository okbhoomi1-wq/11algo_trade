"""Shoonya API Connector"""
import logging, pyotp
from NorenRestApiPy.NorenApi import NorenApi
from src.utils.helpers import load_yaml

logging.basicConfig(level=logging.DEBUG)

class ShoonyaConnector(NorenApi):
    def __init__(self):
        super().__init__()
        creds = load_yaml('config/credentials.yaml')
        otp = pyotp.TOTP(creds['totp_token']).now()
        self.login(
            userid=creds['user'],
            password=creds['password'],
            twoFA=otp,
            vendor_code=creds['vendor_code'],
            api_secret=creds['api_secret'],
            imei=creds['imei']
        )
"""Example usage: api = ShoonyaConnector()"""
