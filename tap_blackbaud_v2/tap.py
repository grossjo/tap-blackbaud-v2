"""BlackbaudV2 tap class."""

from __future__ import annotations

import os

from singer_sdk import Tap
from singer_sdk import typing as th  # JSON schema typing helpers

from tap_blackbaud_v2 import candidate_list_streams, constituent_streams, list_streams, user_streams, directory_streams, user_selected_streams, school_years_streams
from tap_blackbaud_v2.auth import BlackbaudV2Authenticator

import requests
import backoff

CHILD_STREAMS = [
    constituent_streams.ConstituentsByListStream,
]
SPECIFIC_STREAMS = [
    # These are for RENXT customers
    constituent_streams.EducationsStream,
    constituent_streams.AllConstituentsStream,
    constituent_streams.ConstituentListsStream,
    constituent_streams.ConstituentsByListStream,
    # streams.ConstituentLifetimeGivingStream
    # streams.ConstituentFundraiserAssignmentStream
    #directory_streams.DirectoriesStream,
    #directory_streams.DirectoriesResultsStream,
    
    
    # Commenting these out as they were a POC and can be found in the user_selected_streams
    # user_streams.IncomingStudentStream,
    # user_streams.StudentStream,
    # user_streams.CandidateStream,
    # user_streams.ProspectStream,

    # These are for K12 customers
    # avaialbe roles
    user_streams.RolesStream,
    # get users based on role for all time
    user_selected_streams.UserResultsStream,
    
    # get candidates by enrollment year
    candidate_list_streams.CandidateListStream,
    # get enrollment years
    school_years_streams.SchoolYearsStream,

    # students that are enrolled can be put in lists
    # but not as flexible for columns as Skylists which are not available
    # as an api yet
    list_streams.ListOfListsStream,
    list_streams.ListStream,
    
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
        elif response.status_code == 404:       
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
    
    def _get_blackbaud_education_lists(self):
        """Get all education lists from Blackbaud."""
        headers = self.gen_headers()
        headers.update(self.authenticator.auth_headers)
        response = requests.get(
            "https://api.sky.blackbaud.com/school/v1/lists",
            headers=headers,
        )
        response = self.validate_response(response)
        return response.json()
    
    def _get_blackbaud_enrollment_years(self):
        """Get all enrollment years from Blackbaud."""
        headers = self.gen_headers()
        headers.update(self.authenticator.auth_headers)
        response = requests.get(
            "https://api.sky.blackbaud.com/school/v1/years",
            headers=headers,
        )
        response = self.validate_response(response)
        return response.json()
    


    def discover_streams(self) -> list[constituent_streams.BlackbaudV2Stream]:
        self.logger.info("Discovering streams")

        discovered_streams = []
        for stream_class in SPECIFIC_STREAMS:
            try:
                stream_instance = stream_class(tap=self)
                discovered_streams.append(stream_instance)
                self.logger.info(f"Successfully discovered stream: {stream_class.__name__}")
            except Exception as e:
                self.logger.error(f"Failed to discover stream {stream_class.__name__}: {e}")
                self.logger.debug(f"Stream {stream_class.__name__} error details:", exc_info=True)
                continue
        
        self.logger.info(f"Successfully discovered {len(discovered_streams)} out of {len(SPECIFIC_STREAMS)} streams")
        return discovered_streams


if __name__ == "__main__":
    TapBlackbaudV2.cli()
