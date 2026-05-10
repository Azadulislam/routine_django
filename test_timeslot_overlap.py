import os
import django
from datetime import time
from django.core.exceptions import ValidationError

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routineapi.settings')
django.setup()

from timeslot.models import TimeSlot
from organization.models import Organization
from status.models import Status

def test_overlaps():
    print("Starting overlap validation tests...")
    
    # Get or create a status
    status, _ = Status.objects.get_or_create(
        slug='available-time_slot', 
        defaults={'name': 'Available', 'type': 'time_slot'}
    )
    
    # Get or create an organization
    org, _ = Organization.objects.get_or_create(
        code='TESTORG',
        defaults={'name': 'Test Organization', 'external_id': 'TEST_EXT_1'}
    )
    
    # Clean up existing test data
    TimeSlot.objects.filter(slot_name__startswith="Test Slot").delete()
    
    print("1. Creating a base slot (21:00 - 22:00)")
    base_slot = TimeSlot.objects.create(
        slot_name="Test Slot Base",
        start_time=time(21, 0),
        end_time=time(22, 0),
        organization=org,
        status=status,
        is_active=True,
        is_global=False
    )
    
    # Test case 2: Overlapping slot (21:30 - 22:30)
    print("2. Testing overlap (21:30 - 22:30) - Should fail")
    overlap_slot = TimeSlot(
        slot_name="Test Slot Overlap",
        start_time=time(21, 30),
        end_time=time(22, 30),
        organization=org,
        status=status,
        is_active=True,
        is_global=False
    )
    try:
        overlap_slot.clean()
        print("FAIL: Overlap validation did not catch overlap")
    except ValidationError as e:
        print(f"SUCCESS: Caught expected overlap: {e}")

    # Test case 3: Non-overlapping slot (22:00 - 23:00)
    print("3. Testing non-overlapping slot (22:00 - 23:00) - Should pass")
    non_overlap_slot = TimeSlot(
        slot_name="Test Slot Non-Overlap",
        start_time=time(22, 0),
        end_time=time(23, 0),
        organization=org,
        status=status,
        is_active=True,
        is_global=False
    )
    try:
        non_overlap_slot.clean()
        print("SUCCESS: Non-overlapping slot passed validation")
    except ValidationError as e:
        print(f"FAIL: Non-overlapping slot failed validation: {e}")

    # Test case 4: Inactive overlap
    print("4. Testing inactive overlap (21:30 - 22:30) - Should pass")
    inactive_overlap = TimeSlot(
        slot_name="Test Slot Inactive",
        start_time=time(21, 30),
        end_time=time(22, 30),
        organization=org,
        status=status,
        is_active=False,
        is_global=False
    )
    try:
        inactive_overlap.clean()
        print("SUCCESS: Inactive overlapping slot passed validation")
    except ValidationError as e:
        print(f"FAIL: Inactive overlapping slot failed validation: {e}")

    # Test case 5: Global and Org relation
    print("5. Testing global slot overlapping with Org slot (21:30 - 22:30) - Should PASS now")
    global_overlap = TimeSlot(
        slot_name="Test Slot Global Overlap",
        start_time=time(21, 30),
        end_time=time(22, 30),
        status=status,
        is_active=True,
        is_global=True
    )
    try:
        global_overlap.clean()
        print("SUCCESS: Global slot allowed to overlap with Org slot")
    except ValidationError as e:
        print(f"FAIL: Global overlap validation failed: {e}")

    # Clean up
    TimeSlot.objects.filter(slot_name__startswith="Test Slot").delete()
    print("Tests completed.")

if __name__ == "__main__":
    test_overlaps()
