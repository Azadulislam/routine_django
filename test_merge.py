import json
import sys
import os

from routine.services.slot_count_service import SlotCountService

raw_data = {
    "name": "1st Batch_32.pdf",
    "routine_year": "2026",
    "effective_from": "01-04-2026",
    "batch": "1st Batch",
    "department": "Department of Computer Science and Engineering",
    "semester": "2nd Semester",
    "year": "3rd Year",
    "routine_data": {
        "Monday": [
            {
                "slot": 0,
                "course": "CSE 3201",
                "teacher": "SI",
                "room": "104"
            },
            {
                "slot": 1,
                "course": "CSE 3203",
                "teacher": "NH",
                "room": "104"
            },
            {
                "slot": 4,
                "course": "CSE 3209",
                "teacher": "MTI",
                "room": "104"
            }
        ]
    }
}

with open("test_data/slot_data_views.json", "r") as f:
    slot_data = json.load(f)

result = SlotCountService.merge_slot_data_with_parsed_data(raw_data, slot_data)
print(json.dumps(result, indent=2))
