"""Stream type classes for tap-blackbaud-v2."""

from __future__ import annotations

import typing as t
from pathlib import Path
from typing import Optional
from urllib.parse import parse_qsl

from singer_sdk import typing as th

from tap_blackbaud_v2.client import BlackbaudV2Stream

class ConstituentListsStream(BlackbaudV2Stream):
    """
    https://developer.sky.blackbaud.com/api#api=list&operation=GetLists
    """
    name = "constituent_lists"

    path = "/list/v1/lists?list_type=Constituent"

    primary_keys = ["id"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("id", th.StringType),
        th.Property("name", th.StringType),
        th.Property("description", th.StringType),
        th.Property("record_count", th.IntegerType),
        th.Property("date_modified", th.DateTimeType),
        th.Property("last_modified_by_user_name", th.StringType),
        th.Property("last_modified_by_user_id", th.StringType),
        th.Property("is_public", th.BooleanType)
    ).to_dict()


class ConstituentsByListStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=56b76470069a0509c8f1c5b3&operation=ListConstituents
    """
    def __init__(self, list_id = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.list_id = list_id
        self.path = f"/constituent/v1/constituents/?list_id={self.list_id}"

    def __name__(self):
        return self.name

    schema = schema = th.PropertiesList(
        th.Property("id", th.StringType),
        th.Property("list_id", th.StringType),
        th.Property("address", th.ObjectType(
            th.Property("id", th.StringType),
            th.Property("address_lines", th.StringType),
            th.Property("city", th.StringType),
            th.Property("constituent_id", th.StringType),
            th.Property("country", th.StringType),
            th.Property("county", th.StringType),
            th.Property("formatted_address", th.StringType),
            th.Property("inactive", th.BooleanType),
            th.Property("postal_code", th.StringType),
            th.Property("preferred", th.BooleanType),
            th.Property("state", th.StringType)
        )),
        th.Property("age", th.IntegerType),
        th.Property("birthdate", th.ObjectType(
            th.Property("d", th.IntegerType),
            th.Property("m", th.IntegerType),
            th.Property("y", th.IntegerType)
        )),
        th.Property("date_added", th.DateTimeType),
        th.Property("date_modified", th.DateTimeType),
        th.Property("deceased", th.BooleanType),
        th.Property("email", th.ObjectType(
            th.Property("id", th.StringType),
            th.Property("address", th.StringType),
            th.Property("constituent_id", th.StringType),
            th.Property("do_not_email", th.BooleanType),
            th.Property("inactive", th.BooleanType),
            th.Property("primary", th.BooleanType),
            th.Property("type", th.StringType)
        )),
        th.Property("first", th.StringType),
        th.Property("fundraiser_status", th.StringType),
        th.Property("gender", th.StringType),
        th.Property("gives_anonymously", th.BooleanType),
        th.Property("inactive", th.BooleanType),
        th.Property("last", th.StringType),
        th.Property("lookup_id", th.StringType),
        th.Property("middle", th.StringType),
        th.Property("name", th.StringType),
        th.Property("phone", th.ObjectType(
            th.Property("id", th.StringType),
            th.Property("constituent_id", th.StringType),
            th.Property("do_not_call", th.BooleanType),
            th.Property("inactive", th.BooleanType),
            th.Property("number", th.StringType),
            th.Property("primary", th.BooleanType),
            th.Property("type", th.StringType)
        )),
        th.Property("suffix", th.StringType),
        th.Property("title", th.StringType),
        th.Property("type", th.StringType)
    ).to_dict()

    def parse_response(self, response):
        return super().parse_response(response)

    def get_url_params(self, context, next_page_token) -> dict:
        if next_page_token:
            params = dict(parse_qsl(next_page_token.query))
            params.pop("list_id")
            return params
        return {}

    def post_process(self, row, context):
        row["list_id"] = self.list_id
        return row

    def get_child_context(self, record: dict, context: dict | None) -> dict:
        return {
            "constituent_id": record["id"]
        }


class AllConstituentsStream(BlackbaudV2Stream):
    name = "all_constituents"
    path = "/constituent/v1/constituents"
    primary_keys = ["id"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("id", th.StringType),
        th.Property("address", th.ObjectType(
            th.Property("id", th.StringType),
            th.Property("address_lines", th.StringType),
            th.Property("city", th.StringType),
            th.Property("country", th.StringType),
            th.Property("county", th.StringType),
            th.Property("formatted_address", th.StringType),
            th.Property("inactive", th.BooleanType),
            th.Property("postal_code", th.StringType),
            th.Property("preferred", th.BooleanType),
            th.Property("state", th.StringType)
        )),
        th.Property("age", th.IntegerType),
        th.Property("birthdate", th.ObjectType(
            th.Property("d", th.IntegerType),
            th.Property("m", th.IntegerType),
            th.Property("y", th.IntegerType)
        )),
        th.Property("date_added", th.DateTimeType),
        th.Property("date_modified", th.DateTimeType),
        th.Property("deceased", th.BooleanType),
        th.Property("email", th.ObjectType(
            th.Property("id", th.StringType),
            th.Property("address", th.StringType),
            th.Property("do_not_email", th.BooleanType),
            th.Property("inactive", th.BooleanType),
            th.Property("primary", th.BooleanType),
            th.Property("type", th.StringType)
        )),
        th.Property("first", th.StringType),
        th.Property("fundraiser_status", th.StringType),
        th.Property("gender", th.StringType),
        th.Property("gives_anonymously", th.BooleanType),
        th.Property("inactive", th.BooleanType),
        th.Property("last", th.StringType),
        th.Property("lookup_id", th.StringType),
        th.Property("middle", th.StringType),
        th.Property("name", th.StringType),
        th.Property("online_presence", th.ObjectType (
            th.Property("id", th.StringType),
            th.Property("address", th.StringType),
            th.Property("inactive", th.BooleanType),
            th.Property("primary", th.BooleanType),
            th.Property("type", th.StringType)
        )),
        th.Property("phone", th.ObjectType(
            th.Property("id", th.StringType),
            th.Property("do_not_call", th.BooleanType),
            th.Property("inactive", th.BooleanType),
            th.Property("number", th.StringType),
            th.Property("primary", th.BooleanType),
            th.Property("type", th.StringType)
        )),
        th.Property("preferred_name", th.StringType),
        th.Property("spouse", th.ObjectType (
            th.Property("id", th.StringType),
            th.Property("first", th.StringType),
            th.Property("last", th.StringType),
            th.Property("is_head_of_household", th.BooleanType)
        )),
        th.Property("title", th.StringType),
        th.Property("type", th.StringType),
        th.Property("lifetime_giving", th.ObjectType(
            th.Property("consecutive_years_given", th.IntegerType),
            th.Property("total_committed_matching_gifts", th.NumberType),
            th.Property("total_giving", th.NumberType),
            th.Property("total_pledge_balance", th.NumberType),
            th.Property("total_received_giving", th.NumberType),
            th.Property("total_received_matching_gifts", th.NumberType),
            th.Property("total_soft_credits", th.NumberType),
            th.Property("total_years_given", th.IntegerType),
        )),
        th.Property("fundraiser_assignment_list", th.ArrayType(
            th.ObjectType(
                th.Property("id", th.StringType),             # required
                th.Property("campaign_id", th.StringType),    # required
                th.Property("fundraiser_id", th.StringType),  # required
                th.Property("appeal_id", th.StringType),      # optional
                th.Property("fund_id", th.StringType),        # optional
                th.Property("amount", th.NumberType),         # required
                th.Property("start", th.DateTimeType),        # optional
                th.Property("end", th.DateTimeType),          # optional
                th.Property("type", th.StringType),           # required
            )
        ))
    ).to_dict()

    def get_child_context(self, record, context):
        return {
            "constituent_id": record["id"]
        }


class EducationsStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=56b76470069a0509c8f1c5b3&operation=ListConstituentEducationsAllConstituents
    """

    name = "educations"
    path = "/constituent/v1/educations"
    primary_keys = ["id"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("id", th.StringType),
        th.Property("constituent_id", th.StringType),
        th.Property("campus", th.StringType),
        th.Property("class_of", th.StringType),
        th.Property("date_added", th.StringType),
        th.Property("date_entered", th.ObjectType(
            th.Property("d", th.IntegerType),
            th.Property("m", th.IntegerType),
            th.Property("y", th.IntegerType)
        )),
        th.Property("date_graduated", th.ObjectType(
            th.Property("d", th.IntegerType),
            th.Property("m", th.IntegerType),
            th.Property("y", th.IntegerType)
        )),
        th.Property("date_modified", th.StringType),
        th.Property("degree", th.StringType),
        th.Property("majors", th.ArrayType(th.StringType)),
        th.Property("minors", th.ArrayType(th.StringType)),
        th.Property("primary", th.BooleanType),
        th.Property("school", th.StringType),
        th.Property("type", th.StringType)
    ).to_dict()


class ConstituentLifetimeGivingStream(BlackbaudV2Stream):
    def __init__(self, parent_stream_type=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.replication_key = None
        self.path = "/constituent/v1/constituents/{constituent_id}/givingsummary/lifetimegiving"
        self.records_jsonpath = "$"
        self.parent_stream_type = AllConstituentsStream
        if parent_stream_type:
            self.parent_stream_type = parent_stream_type

    schema = th.PropertiesList(
        th.Property("consecutive_years_given", th.IntegerType),
        th.Property("constituent_id", th.StringType),
        th.Property(
            "total_committed_matching_gifts", th.ObjectType(
                th.Property("value", th.IntegerType
            ))),
        th.Property(
            "total_giving", th.ObjectType(
                th.Property("value", th.IntegerType
            ))),
        th.Property(
            "total_pledge_balance", th.ObjectType(
                th.Property("value", th.IntegerType
            ))),
        th.Property(
            "total_received_giving", th.ObjectType(
                th.Property("value", th.IntegerType
            ))),
        th.Property(
            "total_received_matching_gifts", th.ObjectType(
                th.Property("value", th.IntegerType
            ))),
        th.Property(
            "total_soft_credits", th.ObjectType(
                th.Property("value", th.IntegerType
            ))),
        th.Property("total_years_given", th.IntegerType),
    ).to_dict()

    def parse_response(self, response):
        return super().parse_response(response)


class ConstituentFundraiserAssignmentStream(BlackbaudV2Stream):
    def __init__(self, parent_stream_type=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.replication_key = None
        self.path = "/constituent/v1/constituents/{constituent_id}/fundraiserassignments?include_inactive=true"
        self.records_jsonpath = "$"
        self.parent_stream_type = AllConstituentsStream
        if parent_stream_type:
            self.parent_stream_type = parent_stream_type

    schema = th.PropertiesList(
        th.Property("schema", th.StringType)
    ).to_dict()

    def parse_response(self, response):
        return super().parse_response(response)
