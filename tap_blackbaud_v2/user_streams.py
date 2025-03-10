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
from tap_blackbaud_v2 import user_schemas
from tap_blackbaud_v2.client import BlackbaudV2Stream
from tap_blackbaud_v2.paginators import BlackbaudV2PaginatorForChildStreams




class RolesStream(BlackbaudV2Stream):
    """
    https://developer.sky.blackbaud.com/api#api=school&operation=v1rolesget
    """
    name = "roles"

    path = "/school/v1/roles"

    primary_keys = ["id"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("base_role_id", th.IntegerType),
        th.Property("hidden", th.BooleanType),
        th.Property("name", th.StringType),
    ).to_dict()


class IncomingStudentStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=V1UsersExtendedGet
    Base roles
    22 -> Incoming student
    """
  
    name = "incoming_students"
    path = "/school/v1/users/extended?base_role_ids=14"

    primary_keys = ["id"]
    replication_key = None

    # This is the real schema that the stream will use to parse the responses
    schema = user_schemas.filtered_user_schema

class StudentStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=V1UsersExtendedGet
    Base roles
    14 -> student
    """
  
    name = "students"
    path = "/school/v1/users/extended?base_role_ids=14"

    primary_keys = ["id"]
    replication_key = None

    # This is the real schema that the stream will use to parse the responses
    schema = user_schemas.filtered_user_schema

        
class ProspectStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=V1UsersExtendedGet
    Base roles
    558 -> propsects
    """
  
    name = "prospects"
    path = "/school/v1/users/extended?base_role_ids=558"

    primary_keys = ["id"]
    replication_key = None

    # This is the real schema that the stream will use to parse the responses
    schema = user_schemas.filtered_user_schema
class CandidateStream(BlackbaudV2Stream):
    """
    Docs: https://developer.sky.blackbaud.com/api#api=school&operation=V1UsersExtendedGet
    Base roles
    554 -> candidates
    """
  
    name = "candidates"
    path = "/school/v1/users/extended?base_role_ids=554"

    primary_keys = ["id"]
    replication_key = None

    # This is the real schema that the stream will use to parse the responses
    schema = user_schemas.filtered_user_schema

