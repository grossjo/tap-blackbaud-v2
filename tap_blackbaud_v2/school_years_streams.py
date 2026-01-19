"""Stream type classes for tap-blackbaud-v2 school years."""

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
from tap_blackbaud_v2.paginators import BlackbaudV2Paginator


class SchoolYearsStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=v1yearsget
    """
    name = "school_years"
    path = "/school/v1/years"
    primary_keys = ["id"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("school_year_label", th.StringType),
        th.Property("begin_date", th.DateTimeType),
        th.Property("end_date", th.DateTimeType),
        th.Property("current_year", th.BooleanType),
        th.Property("published", th.BooleanType),
    ).to_dict()

    def get_new_paginator(self):
        return BlackbaudV2Paginator()

    def parse_response(self, response):
        """Parse the response and return an iterator of result records.

        Args:
            response: The HTTP ``requests.Response`` object.

        Yields:
            Each record from the source.
        """
        self.logger.info("SchoolYearsStream parse_response")
        json_data = response.json()
        values = json_data.get("value", [])
        for record in values:
            yield record