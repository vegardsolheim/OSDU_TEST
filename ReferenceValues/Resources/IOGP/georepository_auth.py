import json
import datetime
import requests
from os import environ as env
from dotenv import load_dotenv
import logging
load_dotenv(override=True)

# Create a logger instance
logger = logging.getLogger("EpsgManifestGenerator")


class GeoRepCredential():
    def __init__(self):
        self._token_expire = datetime.datetime.now()

    def renew_token(self) -> dict:
        token_now = datetime.datetime.now()
        auth_server_url = env["GEOREPOSITORY_URL"] + "/auth/connect/token"
        auth_data = {"client_id": env["GEOREPOSITORY_CLIENT_ID"],
                    "client_secret": env["GEOREPOSITORY_CLIENT_SECRET"],
                    "grant_type": "client_credentials",
                    "scope" : "GeoRepositoryAPI_Scope"}

        token_response = requests.post(auth_server_url, data=auth_data, verify=True, allow_redirects=False)
        if token_response.status_code !=200:
            error_msg = "Failed to obtain authorization token from Georepository"
            logger.error(f"{error_msg}, status code {token_response.status_code}")
            raise Exception(f"{token_response.status_code}: {error_msg}")

        result = json.loads(token_response.text)
        self._token_expire = token_now + datetime.timedelta(seconds=result["expires_in"])
        token = {}
        token["token_type"] = result["token_type"]
        token["token"] = result["access_token"]
        token["token_expire"] = self._token_expire.strftime("%d.%m.%Y %H.%M.%S")
        self._token = token
        return token


    def get_authorization(self):
        diff = self._token_expire - datetime.datetime.now()
        if diff.total_seconds() < 120.0:
            self.renew_token()

        return f'{self._token["token_type"]} {self._token["token"]}'

    def authorization_headers(self, headers= None):
        if headers:
            headers["Authorization"] = self.get_authorization()
        else:
            return  {"Authorization": self.get_authorization()}

    def get_token(self):
        diff = self._token_expire - datetime.datetime.now()
        if diff.total_seconds() < 120.0:
            self.renew_token()

        return f'{self._token["token"]}'


cred = GeoRepCredential()
