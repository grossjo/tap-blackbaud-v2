"""Stream type classes for tap-blackbaud-v2."""

from __future__ import annotations

import json as json_dict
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

class CandidateListStream(BlackbaudV2Stream):
    """
    https://developer.sky.blackbaud.com/api#api=afe-edems&operation=V1CandidatesGet
    https://api.sky.blackbaud.com/afe-edems/v1/candidates[?school_year][&status][&modified_date][&size][&page][&school_level]

    """
    name = "candidate_list"

    path = "/afe-edems/v1/candidates"


    json_schema = th.PropertiesList(
        th.Property("user", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("first_name", th.StringType),
            th.Property("last_name", th.StringType),
            th.Property("middle_name", th.StringType),
            th.Property("preferred_name", th.StringType),
            th.Property("prefix", th.StringType),
            th.Property("suffix", th.StringType),
            th.Property("email", th.StringType),
            th.Property("cc_email", th.StringType),
            th.Property("gender", th.ObjectType(
                th.Property("abbreviation", th.StringType),
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("pronouns", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("ethnicity", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("is_international", th.BooleanType),
            th.Property("boarding_or_day", th.StringType),
            th.Property("school_program", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("race", th.ArrayType(th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )))
        )),
        th.Property("entering_year", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("description", th.StringType)
        )),
        th.Property("entering_grade", th.ObjectType(
            th.Property("abbreviation", th.StringType),
            th.Property("id", th.IntegerType),
            th.Property("description", th.StringType)
        )),
        th.Property("role", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("description", th.StringType)
        )),
        th.Property("status", th.ObjectType(
            th.Property("date", th.DateTimeType),
            th.Property("id", th.IntegerType),
            th.Property("description", th.StringType)
        )),
        th.Property("school_decision", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("decision", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType),
                th.Property("type", th.ObjectType(
                    th.Property("id", th.IntegerType),
                    th.Property("description", th.StringType)
                ))
            )),
            th.Property("date", th.DateTimeType),
            th.Property("publish_date", th.DateTimeType),
            th.Property("expire_date", th.DateTimeType),
            th.Property("comment", th.StringType),
            th.Property("candidate_response", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("response", th.ObjectType(
                    th.Property("description", th.StringType),
                    th.Property("type", th.ObjectType(
                        th.Property("id", th.IntegerType),
                        th.Property("description", th.StringType)
                    ))
                )),
                th.Property("date", th.DateTimeType),
                th.Property("decline_reason", th.ObjectType(
                    th.Property("id", th.IntegerType),
                    th.Property("description", th.StringType)
                )),
                th.Property("chosen_school", th.ObjectType(
                    th.Property("id", th.IntegerType),
                    th.Property("description", th.StringType)
                ))
            ))
        )),
        th.Property("family_photo", th.ObjectType(
            th.Property("url", th.StringType),
            th.Property("keep_private", th.BooleanType)
        )),
        th.Property("inquiry", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("form", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("source", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("date_submitted", th.DateTimeType),
            th.Property("date_processed", th.DateTimeType)
        )),
        th.Property("referral", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("description", th.StringType),
            th.Property("comment", th.StringType)
        )),
        th.Property("has_i20_form", th.BooleanType),
        th.Property("languages_at_home", th.StringType),
        th.Property("requested_financial_aid", th.BooleanType),
        th.Property("has_iep", th.BooleanType),
        th.Property("has_504_plan", th.BooleanType),
        th.Property("has_private_evaluation", th.BooleanType),
        th.Property("bbtm_family_id", th.IntegerType),
        th.Property("created_by", th.StringType),
        th.Property("created", th.DateTimeType),
        th.Property("modified_by", th.StringType),
        th.Property("modified", th.DateTimeType),
        th.Property("reapply", th.ObjectType(
            th.Property("has_previously_applied", th.BooleanType),
            th.Property("school_comment", th.StringType),
            th.Property("candidate_comment", th.StringType)
        )),
        th.Property("skipped_grade", th.ObjectType(
            th.Property("has_skipped_grade", th.BooleanType),
            th.Property("school_comment", th.StringType),
            th.Property("candidate_comment", th.StringType)
        )),
        th.Property("withdrawn", th.ObjectType(
            th.Property("has_withdrawn", th.BooleanType),
            th.Property("school_comment", th.StringType),
            th.Property("candidate_comment", th.StringType)
        )),
        th.Property("special_concerns", th.ObjectType(
            th.Property("has_special_concerns", th.BooleanType),
            th.Property("school_comment", th.StringType),
            th.Property("candidate_comment", th.StringType)
        )),
        th.Property("educational_support", th.ObjectType(
            th.Property("has_educational_support", th.BooleanType),
            th.Property("documentational_url", th.StringType),
            th.Property("school_comment", th.StringType),
            th.Property("candidate_comment", th.StringType)
        )),
        th.Property("tutoring", th.ObjectType(
            th.Property("requires_tutoring", th.BooleanType),
            th.Property("reason", th.StringType)
        )),
        th.Property("application", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("form", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("date_submitted", th.DateTimeType),
            th.Property("date_processed", th.DateTimeType)
        )),
        th.Property("relationships", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("type", th.StringType),
            th.Property("user", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("first_name", th.StringType),
                th.Property("last_name", th.StringType),
                th.Property("preferred_name", th.StringType),
                th.Property("email", th.StringType)
            ))
        ))),
        th.Property("admissions_staff", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("prefix", th.StringType),
            th.Property("first_name", th.StringType),
            th.Property("middle_name", th.StringType),
            th.Property("last_name", th.StringType),
            th.Property("suffix", th.StringType),
            th.Property("preferred_name", th.StringType),
            th.Property("preferred_last_name", th.StringType),
            th.Property("maiden_name", th.StringType),
            th.Property("email", th.StringType)
        )),
        th.Property("consultant", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("prefix", th.StringType),
            th.Property("first_name", th.StringType),
            th.Property("middle_name", th.StringType),
            th.Property("last_name", th.StringType),
            th.Property("suffix", th.StringType),
            th.Property("preferred_name", th.StringType),
            th.Property("preferred_last_name", th.StringType),
            th.Property("maiden_name", th.StringType),
            th.Property("email", th.StringType)
        )),
        th.Property("sending_school", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("school", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("name", th.StringType)
            )),
            th.Property("type", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("grade_level", th.ObjectType(
                th.Property("abbreviation", th.StringType),
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("date_from", th.DateTimeType),
            th.Property("date_to", th.DateTimeType)
        )),
        th.Property("events", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("name", th.StringType),
            th.Property("start_time", th.DateTimeType),
            th.Property("is_registered", th.BooleanType),
            th.Property("attended", th.BooleanType),
            th.Property("comment", th.StringType)
        ))),
        th.Property("interviews", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("start_time", th.DateTimeType),
            th.Property("end_time", th.DateTimeType),
            th.Property("interviewer_other", th.StringType),
            th.Property("rating", th.IntegerType),
            th.Property("is_rescheduled", th.BooleanType),
            th.Property("comment", th.StringType)
        ))),
        th.Property("visits", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("start_time", th.DateTimeType),
            th.Property("end_time", th.DateTimeType),
            th.Property("guide_other", th.StringType),
            th.Property("is_rescheduled", th.BooleanType),
            th.Property("comment", th.StringType)
        ))),
        th.Property("candidate_checklist", th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("name", th.StringType)
        ))
    ).to_dict()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self._tap.catalog != {}:
            self._schema = self.json_schema

    def get_new_paginator(self):
        self.logger.info("CandidateListStream get_new_paginator")
        return BlackbaudV2PaginatorForChildStreams()

    def generate_blackbaud_candidate_list_schema(self):
        self.logger.info("CandidateListStream generate_blackbaud_candidate_list_schema")
        lists = self._tap._get_blackbaud_enrollment_years()
        prop_lists = []
        self.logger.info(f"Lists: {lists}")
        for list_obj in lists.get("value", []):
            prop_lists.append(th.Property(list_obj["school_year_label"], th.StringType, description=list_obj["id"]))

        return th.PropertiesList(*prop_lists).to_dict()

    @property
    def schema(self):
        """
        Generates a catalog based on the lists from Blackbaud.
        """
        if self._tap.catalog == {}:
            return self.generate_blackbaud_candidate_list_schema()

        return self.json_schema

    @property
    def selected_lists(self):
        """
        Custom function created with the purpose of getting which lists are selected from the
        field map and making it easier to iterate over them on parse_response.
        """
        self.logger.info("CandidateListStream selected_lists")
        selected_lists = []
        blackbaud_schema = self.generate_blackbaud_candidate_list_schema()
        self.logger.info(f"Schema is {blackbaud_schema}")
        # self.logger.info(blackbaud_schema)
        for list_obj in self.metadata.keys():
            if self.metadata[list_obj].selected == True and len(list_obj) != 0:
                selected_lists.append((
                    blackbaud_schema["properties"].get(list_obj[1], {}).get("school_year_label"),
                    list_obj[1]
                ))
        self.logger.info(f"Selected lists func: {selected_lists}")
        return selected_lists

    def _write_schema_message(self) -> None:
        self.logger.info("CandidateListStream _write_schema_message")
        singer.write_message(singer.SchemaMessage(
            stream=self.name,
            schema = self.json_schema,
            key_properties=[]
        ))

    def parse_response(self, response):
        self.logger.info("CandidateListStream parse_response")
        # log the response
        self.logger.info(f"Response: {type(response)}")
        json = response.json()
        values = json.get("value", [])
        for record in values:
            #log json of the record
            self.logger.info(f"Record: {type(record)}")
            #log json of the record
            jr = json_dict.dumps(record, indent=4)
            # self.logger.info(f"Record: {jr}")
            yield record

        # TODO grab next urls

