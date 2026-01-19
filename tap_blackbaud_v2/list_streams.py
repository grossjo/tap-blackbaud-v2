"""Stream type classes for tap-blackbaud-v2."""

from __future__ import annotations

import json
import typing as t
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

class ListOfListsStream(BlackbaudV2Stream):
    """
    https://developer.sky.blackbaud.com/api#api=school&operation=V1ListsGet
    """
    name = "education_lists"

    path = "/school/v1/lists"

    primary_keys = ["id"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("name", th.StringType),
        th.Property("type", th.StringType),
        th.Property("description", th.StringType),
        th.Property('category', th.StringType),
        th.Property('created_by', th.StringType),
        th.Property('created', th.StringType),
        th.Property('last_modified', th.StringType),


    ).to_dict()



class ListStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=V1ListsAdvancedByList_idGet
    """
    name = "school_list"
   
    # fake path, to let the first api call go through
    path = "/school/v1/lists"

   
    json_schema =   th.PropertiesList(
        th.Property("columns", th.ArrayType(th.ObjectType(additional_properties=True)),
        th.Property("list_id", th.IntegerType),
                    
    )).to_dict()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self._tap.catalog != {}:
            self._schema = self.json_schema

    def get_new_paginator(self):
        self.logger.info("Lists get_new_paginator")
        return BlackbaudV2PaginatorForChildStreams()


    def generate_blackbaud_list_schema(self):
        self.logger.info("Lists generate_blackbaud_lists_schema")
        lists = self._tap._get_blackbaud_education_lists()
        prop_lists = []

        for list_obj in lists.get("value", []):
            prop_lists.append(th.Property(list_obj["name"], th.IntegerType, description=list_obj["id"]))

        return th.PropertiesList(*prop_lists).to_dict()

    @property
    def schema(self):
        """
        Generates a catalog based on the lists from Blackbaud.
        """
        
        if self._tap.catalog == {}:
            return self.generate_blackbaud_list_schema()

        return self.json_schema

    @property
    def selected_lists(self):
        """
        Custom function created with the purpose of getting which lists are selected from the
        field map and making it easier to iterate over them on parse_response.
        """
        self.logger.info("Lists selected_lists")
        selected_lists = []
        blackbaud_schema = self.generate_blackbaud_list_schema()
        self.logger.info("HERE")
        self.logger.info(blackbaud_schema)
        for list_obj in self.metadata.keys():
            if self.metadata[list_obj].selected == True and len(list_obj) != 0:
                selected_lists.append((
                    blackbaud_schema["properties"].get(list_obj[1], {}).get("description"),
                    list_obj[1]
                ))
        self.logger.info(f"Selected lists func: {selected_lists}")
        return selected_lists

    def _write_schema_message(self) -> None:
        self.logger.info("Lists _write_schema_message")
        singer.write_message(singer.SchemaMessage(
            stream=self.name,
            schema = self.json_schema,
            key_properties=[]
        ))

    def parse_response(self, response):
        # gets the complete URL for the request
        self.logger.info("Custom parse response on Lists")
        complete_url = "https://api.sky.blackbaud.com/school/v1/lists/advanced" #self.get_url({}).split("?")[0]
        self.logger.info(f"Complete URL: {complete_url}")
        self.logger.info(f"Selected lists: {self.selected_lists}")
        for list_obj in self.selected_lists:
            self.logger.info(f"List object: {list_obj}")
            # Iterates through every list in selected lists and make
            # a request to the API. For each list, it tries to get
            # if we have a next link, if we do, it will continue to
            # request until there is no next link.

            has_next = True
            list_url = complete_url + f"/{list_obj[0]}"
            self.logger.info(f"List URL: {list_url}")
            while has_next:
                self.logger.info(f"Requesting {list_url}")
                headers = self._tap.gen_headers()
                headers.update(self._tap.authenticator.auth_headers)
                prepared_req = self.build_prepared_request(method="GET", url=list_url, headers=headers)
                req = self._request(prepared_req, {})
                response_json = req.json()
                self.logger.info(f"Response: {response_json}")
                self.logger.info(f"type of repsonse: {type(response_json)}")
                results = response_json.get("results", [])
                rows = results.get("rows", [])
                for record in rows:
                    record['list_id'] = list_obj[0]
                    yield record

                has_next_link = response_json.get("next_link") == None or response_json.get("next_link") == ""
                self.logger.info(f"Has next link: {has_next_link}")
                self.logger.info(f"Next link: {response_json.get('next_link')}")
                if has_next_link:
                    has_next = False
                    break

                list_url = response_json.get("next_link")


