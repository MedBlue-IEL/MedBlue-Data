from models.occurrences import Occurrence

test_occurrences_json = [

    {
        "occurrence_code": "OCCURRENCE_CODE_01",
        "sampling_id": 1,
        "occurrence_type": "Especie",
        "basis_of_record": "PreservedSpecimen",
        "occurrence_status": "Present",
        "institution_code": "Instituto de Ecología Litoral (IEL)",
        "institution_id": "G03460631",
        "license": "CC-BY-4.0",
        "rights_holder": "Instituto de Ecología Litoral (IEL)",
        "access_rights": "Solo para uso no comercial",
        "review_status": "PENDING_REVIEW",
        "app_user_id": 0,
        "species_id": 11,
        "identified_by": "J.E.Guillén Nieto",
        "date_identified": "2024-05-14",
        "carlit_id": 7,
        "carlit_report": "Cystoseira manchas raras y dispersas",
        "occurrence_remarks": "Corroboración de informe 2008 (UA)"
    },
    {
        "occurrence_code": "OCCURRENCE_CODE_02",
        "sampling_id": 2,
        "occurrence_type": "CARLIT",
        "basis_of_record": "MaterialSample",
        "occurrence_status": "Absent",
        "institution_code": "Instituto de Ecología Litoral (IEL)",
        "institution_id": "G03460631",
        "license": "CC-BY-4.0",
        "rights_holder": "Instituto de Ecología Litoral (IEL)",
        "access_rights": "Solo para uso no comercial",
        "review_status": "APPROVED",
        "app_user_id": 0,
        "identified_by": "J.E.Guillén Nieto",
        "date_identified": "2025-08-22",
        "carlit_id": 3,
        "carlit_report": "Ellisolandia elongata - Jania virgata",
        "occurrence_remarks": "Corroboración de informe 2008 (UA)"
    },
    {
        "occurrence_code": "OCCURRENCE_CODE_03",
        "sampling_id": 3,
        "occurrence_type": "Especie",
        "basis_of_record": "HumanObservation",
        "occurrence_status": "Present",
        "institution_code": "Instituto de Ecología Litoral (IEL)",
        "institution_id": "G03460631",
        "license": "CC-BY-4.0",
        "rights_holder": "Instituto de Ecología Litoral (IEL)",
        "access_rights": "Solo para uso no comercial",
        "review_status": "RETURNED",
        "app_user_id": 0,
        "species_id": 24,
        "identified_by": "J.E.Guillén Nieto",
        "date_identified": "2026-02-05",
        "occurrence_remarks": "Corroboración de informe 2008 (UA)"
    },
    {
        "occurrence_code": "OCCURRENCE_CODE_04",
        "sampling_id": 4,
        "occurrence_type": "Especie",
        "basis_of_record": "HumanObservation",
        "occurrence_status": "Present",
        "institution_code": "Instituto de Ecología Litoral (IEL)",
        "institution_id": "G03460631",
        "license": "CC-BY-4.0",
        "rights_holder": "Instituto de Ecología Litoral (IEL)",
        "access_rights": "Solo para uso no comercial",
        "review_status": "RETURNED",
        "app_user_id": 0,
        "species_id": 13,
        "identified_by": "J.E.Guillén Nieto",
        "date_identified": "2021-12-05",
        "occurrence_remarks": "Dendropoma. Corroboración de informe 2008 (UA)"
    },
    {
        "occurrence_code": "OCCURRENCE_CODE_05",
        "sampling_id": 4,
        "occurrence_type": "Especie",
        "basis_of_record": "HumanObservation",
        "occurrence_status": "Present",
        "institution_code": "Instituto de Ecología Litoral (IEL)",
        "institution_id": "G03460631",
        "license": "CC-BY-4.0",
        "rights_holder": "Instituto de Ecología Litoral (IEL)",
        "access_rights": "Solo para uso no comercial",
        "review_status": "APPROVED",
        "app_user_id": 0,
        "species_id": 15,
        "identified_by": "J.E.Guillén Nieto",
        "date_identified": "2022-01-09",
        "occurrence_remarks": "Ellisolandia. Corroboración de informe 2008 (UA)"
    }

]

test_occurrences_objects = [Occurrence.model_validate(occurrence) for occurrence in test_occurrences_json]


def get_test_occurrences_json():
    return test_occurrences_json


def get_test_occurrences_objects():
    return test_occurrences_objects
