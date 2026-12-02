from models.campaign_events import CampaignEvent

test_campaign_events_json = [
    {
        "campaign_code": "CAMPAIGN_EVENT_01",
        "project_id": 0,
        "start_date": "2026-12-01T17:04:24.752Z",
        "end_date": "2026-12-02T17:04:24.752Z",
        "campaign_remarks": "this is a first test campaign event",
        "habitat_codes": ["1170"]
    },
    {
        "campaign_code": "CAMPAIGN_EVENT_02",
        "project_id": 0,
        "start_date": "2023-01-01T17:04:24.752Z",
        "end_date": "2024-10-02T17:04:24.752Z",
        "campaign_remarks": "this is a second test campaign event",
        "habitat_codes": ["1170", "1180"]
    },
    {
        "campaign_code": "CAMPAIGN_EVENT_03",
        "project_id": 0,
        "start_date": "2021-01-01T17:04:24.752Z",
        "end_date": "2022-10-02T17:04:24.752Z",
        "campaign_remarks": "this is a second test campaign event",
        "habitat_codes": ["1170", "1180", "8330"]
    }
]

test_campaign_events_objects = [CampaignEvent.model_validate(campaign) for campaign in test_campaign_events_json]

def get_test_campaign_events_json():
    return test_campaign_events_json

def get_test_campaign_events_objects():
    return test_campaign_events_objects