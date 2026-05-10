import os
import django
from datetime import time
from rest_framework import serializers

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routineapi.settings')
django.setup()

from timeslot.models import TimeSlot
from timeslot.serializers import TimeSlotSerializer
from organization.models import Organization
from status.models import Status

def test_serializer_validation():
    print("Testing DRF Serializer validation...")
    
    # Get or create a status
    status, _ = Status.objects.get_or_create(
        slug='available-time_slot', 
        defaults={'name': 'Available', 'type': 'time_slot'}
    )
    
    # Get or create an organization
    org, _ = Organization.objects.get_or_create(
        code='CITY-COL',
        defaults={'name': 'City College', 'external_id': 'CITY_EXT_1'}
    )
    
    # Clean up existing test data
    TimeSlot.objects.filter(slot_name__startswith="Test Serializer").delete()
    
    # 1. Create a base slot
    print("1. Creating base slot (08:00 - 09:00)")
    base_slot = TimeSlot.objects.create(
        slot_name="Test Serializer Base",
        start_time=time(8, 0),
        end_time=time(9, 0),
        organization=org,
        status=status,
        is_active=True
    )
    
    # 2. Test overlap with serializer
    print("2. Testing overlapping slot via serializer - Should raise DRF ValidationError")
    data = {
        'slot_name': 'Test Serializer Overlap',
        'start_time': '08:30:00',
        'end_time': '09:30:00',
        'organization': org.pk,
        'status': 'available-time_slot',
        'is_active': True
    }
    
    serializer = TimeSlotSerializer(data=data)
    if serializer.is_valid():
        print("FAIL: Serializer should have been invalid")
    else:
        print(f"SUCCESS: Serializer caught error: {serializer.errors}")

    # Clean up
    TimeSlot.objects.filter(slot_name__startswith="Test Serializer").delete()
    print("Tests completed.")

if __name__ == "__main__":
    test_serializer_validation()
