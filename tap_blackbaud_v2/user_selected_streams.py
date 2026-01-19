"""Stream type classes for tap-blackbaud-v2."""

from __future__ import annotations

import json
import typing as t
import time
from pathlib import Path
from typing import Optional
from urllib.parse import parse_qsl

import singer_sdk._singerlib.messages as singer

from singer_sdk import typing as th
from singer_sdk.mapper import CustomStreamMap
from singer_sdk.helpers.jsonpath import extract_jsonpath
from tap_blackbaud_v2 import user_schemas
from tap_blackbaud_v2.client import BlackbaudV2Stream
from tap_blackbaud_v2.paginators import BlackbaudV2PaginatorForChildStreams

class UserResultsStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=V1UsersExtendedGet
    Base roles
    22 -> Incoming student
    14 -> student
    554 -> candidate
    558 -> prospects
    """
    name = "user_results"
   
    path = "/school/v1/users/extended?base_role_ids=554"

    # This is the real schema that the stream will use to parse the responses
    json_schema = user_schemas.filtered_user_schema

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self._tap.catalog != {}:
            self._schema = self.json_schema

    def get_new_paginator(self):
        self.logger.info("UserResultsStream get_new_paginator")
        return BlackbaudV2PaginatorForChildStreams()

    # def request_records(self, context):
    #     self.logger.info("UserResultsStream request_records")
    #     return []

    # def prepare_request(self, context, next_page_token):
    #     return None

    def generate_blackbaud_user_schema(self):
        self.logger.info("UserResultsStream generate_blackbaud_lists_schema")
        lists = self._tap._get_blackbaud_roles()
        prop_lists = []

        for list_obj in lists.get("value", []):
            prop_lists.append(th.Property(list_obj["name"], th.IntegerType, description=list_obj["base_role_id"]))

        return th.PropertiesList(*prop_lists).to_dict()

    @property
    def schema(self):
        """
        Generates a catalog based on the lists from Blackbaud.
        """
        # self.logger.info("UserResultsStream schema")
        if self._tap.catalog == {}:
            return self.generate_blackbaud_user_schema()

        return self.json_schema

    @property
    def selected_lists(self):
        """
        Custom function created with the purpose of getting which lists are selected from the
        field map and making it easier to iterate over them on parse_response.
        """
        self.logger.info("UserResultsStream selected_lists")
        selected_lists = []
        blackbaud_schema = self.generate_blackbaud_user_schema()
        self.logger.info("HERE")
        # self.logger.info(blackbaud_schema)
        for list_obj in self.metadata.keys():
            if self.metadata[list_obj].selected == True and len(list_obj) != 0:
                selected_lists.append((
                    blackbaud_schema["properties"].get(list_obj[1], {}).get("description"),
                    list_obj[1]
                ))
        self.logger.info(f"Selected lists func: {selected_lists}")
        return selected_lists

    def _write_schema_message(self) -> None:
        self.logger.info("UserResultsStream _write_schema_message")
        singer.write_message(singer.SchemaMessage(
            stream=self.name,
            schema = self.json_schema,
            key_properties=[]
        ))

    def parse_response(self, response):
        # gets the complete URL for the request
        self.logger.info("Custom parse response on UserResultsStream")
        complete_url = self.get_url({}).split("?")[0]
        self.logger.info(f"Complete URL: {complete_url}")
        self.logger.info(f"Selected lists: {self.selected_lists}")
        for list_obj in self.selected_lists:
            self.logger.info(f"List object: {list_obj}")
            # Iterates through every list in selected lists and make
            # a request to the API. For each list, it tries to get
            # if we have a next link, if we do, it will continue to
            # request until there is no next link.

            has_next = True
            list_url = complete_url + f"?base_role_ids={list_obj[0]}"
            self.logger.info(f"List URL: {list_url}")
            while has_next:
                self.logger.info(f"Requesting {list_url}")
                headers = self._tap.gen_headers()
                headers.update(self._tap.authenticator.auth_headers)
                
                # Add retry logic - attempt once more on failure
                max_attempts = 2
                attempt_count = 0
                req = None
                
                while attempt_count < max_attempts:
                    try:
                        prepared_req = self.build_prepared_request(method="GET", url=list_url, headers=headers)
                        req = self._request(prepared_req, {})
                        break  # Success, exit retry loop
                    except Exception as e:
                        attempt_count += 1
                        if attempt_count < max_attempts:
                            self.logger.info(f"Request failed. Retrying... : {str(e)}")
                            time.sleep(1)  # Wait 1 second before retry
                        else:
                            self.logger.error(f"Request failed after retry. Moving on. : {str(e)}")
                            break
                
                # If all attempts failed, move to next list
                if req is None:
                    self.logger.info("Skipping request for this list due to failure.")
                    self.logger.info(f"List URL: {list_url}")
                    has_next = False
                    continue
                
                response_json = req.json()
                for record in response_json.get("value", []):
                    record["base_role_id"] = list_obj[0]
                    record['addresses'] = json.dumps(record.get('addresses', []))
                    record['phones'] = json.dumps(record.get('phones', []))
                    record['education'] = json.dumps(record.get('education', []))
                    record['roles'] = json.dumps(record.get('roles', []))                    
                    yield record

                # next link format: /school/v1/users/extended?base_role_ids=1&marker=3292914
                no_next_link = response_json.get("next_link") == None or response_json.get("next_link") == ""
                self.logger.info(f"Has next link: {no_next_link}")
                self.logger.info(f"Next link: {response_json.get('next_link')}")
                if no_next_link:
                    has_next = False
                    break

                next_link = response_json.get("next_link")
                split_link_params = next_link.split("?")[1]
                list_url =  complete_url + "?" + split_link_params
                self.logger.info(f"Next link: {next_link}")
                self.logger.info(f"List URL: {list_url}")


