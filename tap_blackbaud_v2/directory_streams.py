"""Stream type classes for tap-blackbaud-v2."""

from __future__ import annotations

import typing as t
from pathlib import Path
from typing import Optional
from urllib.parse import parse_qsl

import singer_sdk._singerlib.messages as singer

from singer_sdk import typing as th
from singer_sdk.mapper import CustomStreamMap
from singer_sdk.helpers.jsonpath import extract_jsonpath
from tap_blackbaud_v2.client import BlackbaudV2Stream
from tap_blackbaud_v2.paginators import BlackbaudV2PaginatorForChildStreams
class DirectoriesStream(BlackbaudV2Stream):
    """
    https://developer.sky.blackbaud.com/api#api=school&operation=V1DirectoriesGet
    """
    name = "directories"

    path = "/school/v1/directories"

    primary_keys = ["id"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("id", th.StringType),
        th.Property("name", th.StringType),
        th.Property("sort", th.StringType),
    ).to_dict()


class DirectoriesResultsStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=V1DirectoriesByDirectory_idGet
    """
    name = "directories_results"
    path = "school/v1/directories/"

    # This is the real schema that the stream will use to parse the responses
    json_schema = th.PropertiesList(
        th.Property("user_id", th.IntegerType),
        th.Property("first_name", th.StringType),
        th.Property("last_name", th.StringType),
        th.Property("email", th.StringType),
        th.Property("address_line1", th.StringType),
        th.Property("address_line2", th.StringType),
        th.Property("address_line3", th.StringType),
        th.Property("city", th.StringType),
        th.Property("state", th.StringType),
        th.Property("zip", th.StringType),
        th.Property("country", th.StringType),
        th.Property("home_phone", th.StringType),
        th.Property("cell_phone", th.StringType),
        th.Property("office_phone", th.StringType),
        th.Property("home_phone2", th.StringType),
        th.Property("has_relationships", th.BooleanType),
        th.Property("prefix", th.StringType),
        th.Property("preferred_name", th.StringType),
        th.Property("profile_photo", th.StringType),
        th.Property("middlename", th.StringType),
        th.Property("maiden_name", th.StringType),
        th.Property("suffix", th.StringType),
        th.Property("grad_year", th.StringType),
        th.Property("grade", th.StringType),
        th.Property("grade_display", th.StringType),
        th.Property("department", th.StringType),
        th.Property("department_display", th.StringType),
        th.Property("spouse_id", th.IntegerType),
        th.Property("child_names", th.StringType),
        th.Property("grade_numeric", th.IntegerType),
        th.Property("grade_numeric_display", th.StringType),
        th.Property("total_count", th.IntegerType),
        th.Property("deceased", th.BooleanType),
        th.Property("student", th.BooleanType),
        th.Property("preferred_address_id", th.IntegerType),
        th.Property("preferred_address_lat", th.NumberType),
        th.Property("preferred_address_lng", th.NumberType),
        th.Property("job_title", th.StringType)
    ).to_dict()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self._tap.catalog != {}:
            self._schema = self.json_schema

    def get_new_paginator(self):
        return BlackbaudV2PaginatorForChildStreams()

    def generate_blackbaud_lists_schema(self):
        lists = self._tap._get_blackbaud_directories()
        prop_lists = []

        for list_obj in lists.get("value", []):
            prop_lists.append(th.Property(list_obj["name"], th.StringType, description=list_obj["id"]))

        return th.PropertiesList(*prop_lists).to_dict()

    @property
    def schema(self):
        """
        Generates a catalog based on the lists from Blackbaud.
        """
        if self._tap.catalog == {}:
            return self.generate_blackbaud_lists_schema()

        return self.json_schema

    @property
    def selected_lists(self):
        """
        Custom function created with the purpose of getting which lists are selected from the
        field map and making it easier to iterate over them on parse_response.
        """
        selected_lists = []
        blackbaud_schema = self.generate_blackbaud_lists_schema()
        print("HERE")
        print(blackbaud_schema)
        for list_obj in self.metadata.keys():
            if self.metadata[list_obj].selected == True and len(list_obj) != 0:
                selected_lists.append((
                    blackbaud_schema["properties"].get(list_obj[1], {}).get("description"),
                    list_obj[1]
                ))
        return selected_lists

    def _write_schema_message(self) -> None:
        singer.write_message(singer.SchemaMessage(
            stream=self.name,
            schema = self.json_schema,
            key_properties=[]
        ))

    def parse_response(self, response):
        # gets the complete URL for the request
        self.logger.info("Custom parse response on DirectoriesResultsStream")
        complete_url = self.get_url({}).split("?")[0]
        for list_obj in self.selected_lists:
            # Iterates through every list in selected lists and make
            # a request to the API. For each list, it tries to get
            # if we have a next link, if we do, it will continue to
            # request until there is no next link.

            has_next = True
            list_url = complete_url + f"{list_obj[0]}"
            while has_next:
                self.logger.info(f"Requesting {list_url}")
                headers = self._tap.gen_headers()
                headers.update(self._tap.authenticator.auth_headers)
                prepared_req = self.build_prepared_request(method="GET", url=list_url, headers=headers)
                req = self._request(prepared_req, {})
                response_json = req.json()
                for record in response_json.get("value", []):
                    record["directory_id"] = list_obj[0]
                    yield record

                has_next_link = response_json.get("next_link") == None
                if has_next_link:
                    has_next = False
                    break

                list_url = response_json.get("next_link")


