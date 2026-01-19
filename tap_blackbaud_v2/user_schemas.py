
from singer_sdk import typing as th

full_user_schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("base_role_id", th.IntegerType),
        th.Property("addresses", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("address_type", th.StringType),
            th.Property("salutations", th.ObjectType(
                th.Property("informal", th.StringType),
                th.Property("formal", th.StringType),
                th.Property("household", th.StringType)
            )),
            th.Property("city", th.StringType),
            th.Property("country", th.StringType),
            th.Property("line_one", th.StringType),
            th.Property("line_two", th.StringType),
            th.Property("line_three", th.StringType),
            th.Property("mailing_address", th.BooleanType),
            th.Property("postal_code", th.StringType),
            th.Property("primary", th.BooleanType),
            th.Property("province", th.StringType),
            th.Property("region", th.StringType),
            th.Property("shared", th.BooleanType),
            th.Property("state", th.StringType),
            th.Property("type_id", th.IntegerType),
            th.Property("user_id", th.IntegerType)
        ))),
        th.Property("abroad", th.BooleanType),
        th.Property("affiliation", th.StringType),
        th.Property("audit_date", th.DateTimeType),
        th.Property("birth_date", th.DateTimeType),
        th.Property("birth_place", th.StringType),
        th.Property("boarding_or_day", th.StringType),
        th.Property("cc_email_active", th.BooleanType),
        th.Property("chat_service", th.StringType),
        th.Property("citizenship", th.StringType),
        th.Property("created_date", th.DateTimeType),
        th.Property("custom_field_one", th.StringType),
        th.Property("custom_field_two", th.StringType),
        th.Property("custom_field_three", th.StringType),
        th.Property("custom_field_four", th.StringType),
        th.Property("custom_field_five", th.StringType),
        th.Property("custom_field_six", th.StringType),
        th.Property("custom_field_seven", th.StringType),
        th.Property("custom_field_eight", th.StringType),
        th.Property("custom_field_nine", th.StringType),
        th.Property("custom_field_ten", th.StringType),
        th.Property("deceased", th.BooleanType),
        th.Property("deceased_date", th.DateTimeType),
        th.Property("depart_date", th.DateTimeType),
        th.Property("display", th.StringType),
        th.Property("education", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("degree", th.StringType),
            th.Property("field", th.StringType),
            th.Property("grad_year", th.StringType),
            th.Property("major", th.StringType),
            th.Property("school", th.StringType),
            th.Property("sort_order", th.IntegerType)
        ))),
        th.Property("email", th.StringType),
        th.Property("cc_email", th.StringType),
        th.Property("email_active", th.BooleanType),
        th.Property("enroll_date", th.DateTimeType),
        th.Property("ethnicity", th.StringType),
        th.Property("first_name", th.StringType),
        th.Property("gender", th.StringType),
        th.Property("gender_description", th.StringType),
        th.Property("greeting", th.StringType),
        th.Property("host_id", th.StringType),
        th.Property("home_languages", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("description", th.StringType)
        ))),
        th.Property("is_responsible_signer", th.BooleanType),
        th.Property("in_state", th.ObjectType(
            th.Property("resident", th.StringType),
            th.Property("county", th.StringType),
            th.Property("from_date", th.DateTimeType)
        )),
        th.Property("international", th.StringType),
        th.Property("last_modified_date", th.DateTimeType),
        th.Property("last_name", th.StringType),
        th.Property("last_sync_date", th.DateTimeType),
        th.Property("latino_hispanic", th.StringType),
        th.Property("legacy_user_name", th.StringType),
        th.Property("living_arrangement", th.StringType),
        th.Property("lost", th.BooleanType),
        th.Property("locker", th.ObjectType(
            th.Property("number", th.StringType),
            th.Property("combo", th.StringType)
        )),
        th.Property("maiden_name", th.StringType),
        th.Property("mailbox", th.ObjectType(
            th.Property("number", th.StringType),
            th.Property("combo", th.StringType)
        )),
        th.Property("middle_name", th.StringType),
        th.Property("misc_bio", th.StringType),
        th.Property("nick_name", th.StringType),
        th.Property("occupations", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("begin_date", th.DateTimeType),
            th.Property("business_name", th.StringType),
            th.Property("current", th.BooleanType),
            th.Property("end_date", th.DateTimeType),
            th.Property("industry", th.StringType),
            th.Property("job_function", th.StringType),
            th.Property("matching_gift", th.BooleanType),
            th.Property("organization", th.StringType),
            th.Property("parent_company", th.StringType),
            th.Property("profession", th.StringType),
            th.Property("specialty", th.StringType),
            th.Property("title", th.StringType),
            th.Property("url", th.StringType),
            th.Property("user_id", th.IntegerType),
            th.Property("years_employed", th.IntegerType)
        ))),
        th.Property("online_presences", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("type", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("link", th.StringType)
        ))),
        th.Property("passport", th.ObjectType(
            th.Property("number", th.StringType),
            th.Property("expire_date", th.DateTimeType)
        )),
        th.Property("personal_bio", th.StringType),
        th.Property("personal_website", th.StringType),
        th.Property("phones", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("phone_type", th.StringType),
            th.Property("index_id", th.IntegerType),
            th.Property("number", th.StringType),
            th.Property("type_id", th.IntegerType),
            th.Property("user_id", th.IntegerType),
            th.Property("links", th.ArrayType(th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("shared", th.BooleanType),
                th.Property("shared_relationship", th.StringType),
                th.Property("shared_user", th.StringType),
                th.Property("type_id", th.StringType),
                th.Property("user_id", th.IntegerType)
            )))
        ))),
        th.Property("prefix", th.StringType),
        th.Property("preferred_name", th.StringType),
        th.Property("primary_language", th.StringType),
        th.Property("profile_photo", th.ObjectType(
            th.Property("photo_url", th.StringType),
            th.Property("thumbnail_url", th.StringType)
        )),
        th.Property("profile_url", th.StringType),
        th.Property("pronouns", th.StringType),
        th.Property("public_bio", th.StringType),
        th.Property("races", th.ArrayType(th.ObjectType(
            th.Property("race_type_id", th.IntegerType),
            th.Property("description", th.StringType),
            th.Property("user_race_id", th.IntegerType),
            th.Property("user_id", th.IntegerType)
        ))),
        th.Property("relationships", th.ArrayType(th.ObjectType(
            th.Property("comment", th.StringType),
            th.Property("contact", th.BooleanType),
            th.Property("first_name", th.StringType),
            th.Property("last_name", th.StringType),
            th.Property("list_as_parent", th.BooleanType),
            th.Property("parental_access", th.BooleanType),
            th.Property("primary", th.BooleanType),
            th.Property("relationship", th.IntegerType),
            th.Property("resides_with", th.BooleanType),
            th.Property("show_parent", th.BooleanType),
            th.Property("tuition_responsible_signer", th.BooleanType),
            th.Property("type_id", th.IntegerType),
            th.Property("user_one_id", th.IntegerType),
            th.Property("user_one_role", th.StringType),
            th.Property("user_two_id", th.IntegerType)
        ))),
        th.Property("religion", th.StringType),
        th.Property("retire_date", th.DateTimeType),
        th.Property("roles", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("base_role_id", th.IntegerType),
            th.Property("hidden", th.BooleanType),
            th.Property("name", th.StringType)
        ))),
        th.Property("screen_name", th.StringType),
        th.Property("school_program", th.StringType),
        th.Property("state_id", th.StringType),
        th.Property("student_id", th.StringType),
        th.Property("student_info", th.ObjectType(
            th.Property("grade_id", th.IntegerType),
            th.Property("grade_level_id", th.IntegerType),
            th.Property("grad_year", th.StringType),
            th.Property("grade_level", th.StringType),
            th.Property("grade_level_description", th.StringType),
            th.Property("grade_level_abbreviation", th.StringType),
            th.Property("grade_level_name", th.StringType),
            th.Property("school_levels", th.ArrayType(th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("abbreviation", th.StringType),
                th.Property("name", th.StringType)
            )))
        )),
        th.Property("suffix", th.StringType),
        th.Property("username", th.StringType),
        th.Property("visa", th.ObjectType(
            th.Property("number", th.StringType),
            th.Property("status", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("type", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("issue_date", th.DateTimeType),
            th.Property("expire_date", th.DateTimeType)
        )),
        th.Property("preferred_last_name", th.StringType)).to_dict()

filtered_user_schema = full_user_schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("base_role_id", th.IntegerType),
        th.Property("checklists", th.StringType),
        th.Property("addresses", th.OneOf(th.StringType, th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("address_type", th.StringType),
            th.Property("salutations", th.ObjectType(
                th.Property("informal", th.StringType),
                th.Property("formal", th.StringType),
                th.Property("household", th.StringType)
            )),
            th.Property("city", th.StringType),
            th.Property("country", th.StringType),
            th.Property("line_one", th.StringType),
            th.Property("line_two", th.StringType),
            th.Property("line_three", th.StringType),
            th.Property("mailing_address", th.BooleanType),
            th.Property("postal_code", th.StringType),
            th.Property("primary", th.BooleanType),
            th.Property("province", th.StringType),
            th.Property("region", th.StringType),
            th.Property("shared", th.BooleanType),
            th.Property("state", th.StringType),
            th.Property("type_id", th.IntegerType),
            th.Property("user_id", th.IntegerType)
        ))),
        th.Property("abroad", th.BooleanType),
        th.Property("affiliation", th.StringType),
        th.Property("audit_date", th.DateTimeType),
        th.Property("birth_date", th.DateTimeType),
        th.Property("birth_place", th.StringType),
        th.Property("boarding_or_day", th.StringType),
        th.Property("cc_email_active", th.BooleanType),
        th.Property("chat_service", th.StringType),
        th.Property("citizenship", th.StringType),
        th.Property("created_date", th.DateTimeType),
        th.Property("custom_field_one", th.StringType),
        th.Property("custom_field_two", th.StringType),
        th.Property("custom_field_three", th.StringType),
        th.Property("custom_field_four", th.StringType),
        th.Property("custom_field_five", th.StringType),
        th.Property("custom_field_six", th.StringType),
        th.Property("custom_field_seven", th.StringType),
        th.Property("custom_field_eight", th.StringType),
        th.Property("custom_field_nine", th.StringType),
        th.Property("custom_field_ten", th.StringType),
        th.Property("deceased", th.BooleanType),
        th.Property("deceased_date", th.DateTimeType),
        th.Property("depart_date", th.DateTimeType),
        th.Property("display", th.StringType),
        th.Property("education", th.OneOf(th.StringType, th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("degree", th.StringType),
            th.Property("field", th.StringType),
            th.Property("grad_year", th.StringType),
            th.Property("major", th.StringType),
            th.Property("school", th.StringType),
            th.Property("sort_order", th.IntegerType)
        ))),
        th.Property("email", th.StringType),
        th.Property("cc_email", th.StringType),
        th.Property("email_active", th.BooleanType),
        th.Property("enroll_date", th.DateTimeType),
        th.Property("ethnicity", th.StringType),
        th.Property("first_name", th.StringType),
        th.Property("gender", th.StringType),
        th.Property("gender_description", th.StringType),
        th.Property("greeting", th.StringType),
        th.Property("host_id", th.StringType),
        th.Property("home_languages", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("description", th.StringType)
        ))),
        th.Property("is_responsible_signer", th.BooleanType),
        th.Property("in_state", th.ObjectType(
            th.Property("resident", th.StringType),
            th.Property("county", th.StringType),
            th.Property("from_date", th.DateTimeType)
        )),
        th.Property("international", th.StringType),
        th.Property("last_modified_date", th.DateTimeType),
        th.Property("last_name", th.StringType),
        th.Property("last_sync_date", th.DateTimeType),
        th.Property("latino_hispanic", th.StringType),
        th.Property("legacy_user_name", th.StringType),
        th.Property("living_arrangement", th.StringType),
        th.Property("lost", th.BooleanType),
        th.Property("maiden_name", th.StringType),
        th.Property("middle_name", th.StringType),
        th.Property("misc_bio", th.StringType),
        th.Property("nick_name", th.StringType),
        th.Property("occupations", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("begin_date", th.DateTimeType),
            th.Property("business_name", th.StringType),
            th.Property("current", th.BooleanType),
            th.Property("end_date", th.DateTimeType),
            th.Property("industry", th.StringType),
            th.Property("job_function", th.StringType),
            th.Property("matching_gift", th.BooleanType),
            th.Property("organization", th.StringType),
            th.Property("parent_company", th.StringType),
            th.Property("profession", th.StringType),
            th.Property("specialty", th.StringType),
            th.Property("title", th.StringType),
            th.Property("url", th.StringType),
            th.Property("user_id", th.IntegerType),
            th.Property("years_employed", th.IntegerType)
        ))),
        th.Property("online_presences", th.ArrayType(th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("type", th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("description", th.StringType)
            )),
            th.Property("link", th.StringType)
        ))),
        th.Property("personal_bio", th.StringType),
        th.Property("personal_website", th.StringType),
        th.Property("phones", th.OneOf(th.StringType, th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("phone_type", th.StringType),
            th.Property("index_id", th.IntegerType),
            th.Property("number", th.StringType),
            th.Property("type_id", th.IntegerType),
            th.Property("user_id", th.IntegerType),
            th.Property("links", th.ArrayType(th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("shared", th.BooleanType),
                th.Property("shared_relationship", th.StringType),
                th.Property("shared_user", th.StringType),
                th.Property("type_id", th.StringType),
                th.Property("user_id", th.IntegerType)
            )))
        ))),
        th.Property("prefix", th.StringType),
        th.Property("preferred_name", th.StringType),
        th.Property("primary_language", th.StringType),
        th.Property("profile_photo", th.ObjectType(
            th.Property("photo_url", th.StringType),
            th.Property("thumbnail_url", th.StringType)
        )),
        th.Property("profile_url", th.StringType),
        th.Property("pronouns", th.StringType),
        th.Property("public_bio", th.StringType),
        th.Property("races", th.ArrayType(th.ObjectType(
            th.Property("race_type_id", th.IntegerType),
            th.Property("description", th.StringType),
            th.Property("user_race_id", th.IntegerType),
            th.Property("user_id", th.IntegerType)
        ))),
        th.Property("relationships", th.ArrayType(th.ObjectType(
            th.Property("comment", th.StringType),
            th.Property("contact", th.BooleanType),
            th.Property("first_name", th.StringType),
            th.Property("last_name", th.StringType),
            th.Property("list_as_parent", th.BooleanType),
            th.Property("parental_access", th.BooleanType),
            th.Property("primary", th.BooleanType),
            th.Property("relationship", th.IntegerType),
            th.Property("resides_with", th.BooleanType),
            th.Property("show_parent", th.BooleanType),
            th.Property("tuition_responsible_signer", th.BooleanType),
            th.Property("type_id", th.IntegerType),
            th.Property("user_one_id", th.IntegerType),
            th.Property("user_one_role", th.StringType),
            th.Property("user_two_id", th.IntegerType)
        ))),
        th.Property("religion", th.StringType),
        th.Property("retire_date", th.DateTimeType),
        th.Property("roles", th.OneOf(th.StringType, th.ObjectType(
            th.Property("id", th.IntegerType),
            th.Property("base_role_id", th.IntegerType),
            th.Property("hidden", th.BooleanType),
            th.Property("name", th.StringType)
        ))),
        th.Property("screen_name", th.StringType),
        th.Property("school_program", th.StringType),
        th.Property("state_id", th.StringType),
        th.Property("student_id", th.StringType),
        th.Property("student_info", th.ObjectType(
            th.Property("grade_id", th.IntegerType),
            th.Property("grade_level_id", th.IntegerType),
            th.Property("grad_year", th.StringType),
            th.Property("grade_level", th.StringType),
            th.Property("grade_level_description", th.StringType),
            th.Property("grade_level_abbreviation", th.StringType),
            th.Property("grade_level_name", th.StringType),
            th.Property("school_levels", th.ArrayType(th.ObjectType(
                th.Property("id", th.IntegerType),
                th.Property("abbreviation", th.StringType),
                th.Property("name", th.StringType)
            )))
        )),
        th.Property("suffix", th.StringType),
        th.Property("username", th.StringType),
        th.Property("preferred_last_name", th.StringType)).to_dict()
