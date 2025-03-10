"""BlackbaudV2 tap class."""

from __future__ import annotations

import os

from singer_sdk import Tap
from singer_sdk import typing as th  # JSON schema typing helpers

from tap_blackbaud_v2 import constituent_streams, user_streams, directory_streams, user_selected_streams
from tap_blackbaud_v2.auth import BlackbaudV2Authenticator

import requests
import backoff

CHILD_STREAMS = [
    constituent_streams.ConstituentsByListStream,
]
SPECIFIC_STREAMS = [
    constituent_streams.EducationsStream,
    constituent_streams.AllConstituentsStream,
    constituent_streams.ConstituentListsStream,
    constituent_streams.ConstituentsByListStream,
    directory_streams.DirectoriesStream,
    directory_streams.DirectoriesResultsStream,
    user_streams.RolesStream,
    user_streams.IncomingStudentStream,
    user_streams.StudentStream,
    user_streams.CandidateStream,
    user_streams.ProspectStream,
    user_selected_streams.UserResultsStream,

    # streams.ConstituentLifetimeGivingStream
    # streams.ConstituentFundraiserAssignmentStream
]

class TapBlackbaudV2(Tap):
    """BlackbaudV2 tap class."""

    name = "tap-blackbaud-v2"
    tap_name = name
    config_file = os.getcwd() + "/config.json"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._tap = self

    config_jsonschema = th.PropertiesList(
        th.Property("client_id", th.StringType, required=True),
        th.Property("client_secret", th.StringType, required=True),
        th.Property("refresh_token", th.StringType, required=True),
        th.Property("redirect_uri", th.StringType, required=True),
        th.Property("subscription_key", th.StringType, required=True),
        th.Property("start_date", th.DateTimeType)
    ).to_dict()

    @property
    def authenticator(self) -> BlackbaudV2Authenticator:
        """Return a new authenticator object."""
        return BlackbaudV2Authenticator(self)

    def validate_response(self, response):
        if response.status_code == 200:
            return response

        try:
            content = response.json()
        except:
            content = {}

        if response.status_code == 400 and content.get("error") == "invalid_grant":
            self.authenticator.update_access_token()
        elif response.status_code == 404 and content.get("error") == "not_found":
            self.logger.info(f"Resource not found in Blackbaud may not have access to it: {content}")
        else:
            self.logger.info(f"error was {content}")
            self.logger.info(f"status code was {response.status_code}")
            self.logger.info(f"response was {response}")
            response.raise_for_status()

        return response

    def gen_headers(self):
        headers = {}
        if self.config.get("subscription_key"):
            headers['Bb-Api-Subscription-Key'] = self.config["subscription_key"]

        return headers

    @backoff.on_exception(backoff.expo, requests.exceptions.RequestException, max_time=60)
    def _get_blackbaud_lists(self):
        """Get all constituent lists from Blackbaud."""

        headers = self.gen_headers()
        headers.update(self.authenticator.auth_headers)
        response = requests.get(
            "https://api.sky.blackbaud.com/list/v1/lists?list_type=Constituent",
            headers=headers,
        )
        response = self.validate_response(response)
        return response.json()
    def _get_blackbaud_directories(self):
        """Get all directories from Blackbaud."""
        
        headers = self.gen_headers()
        headers.update(self.authenticator.auth_headers)
        response = requests.get(
            "https://api.sky.blackbaud.com/school/v1/directories",
            headers=headers,
        )
        response = self.validate_response(response)
        return response.json()
    

    def _get_blackbaud_roles(self):
        """Get all roles from Blackbaud."""
        
        headers = self.gen_headers()
        headers.update(self.authenticator.auth_headers)
        response = requests.get(
            "https://api.sky.blackbaud.com/school/v1/roles",
            headers=headers,
        )
        response = self.validate_response(response)
        return response.json()

    def discover_streams(self) -> list[constituent_streams.BlackbaudV2Stream]:
        self.logger.info("Discovering streams")
        lists = self._get_blackbaud_lists()

        return [stream_class(tap=self) for stream_class in SPECIFIC_STREAMS]


if __name__ == "__main__":
    TapBlackbaudV2.cli()
