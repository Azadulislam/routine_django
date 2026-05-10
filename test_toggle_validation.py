import os
import django
from datetime import time
# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routineapi.settings')
django.setup()

from rest_framework.test import APIRequestFactory, force_authenticate
from timeslot.models import TimeSlot
from timeslot.views import TimeSlotViewSet
from organization.models import Organization
from status.models import Status
from django.contrib.auth.models import User

def test_toggle_active_validation():
    print("Testing toggle_active validation...")
    
    # Setup data
    status, _ = Status.objects.get_or_create(
        slug='available-time_slot', 
        defaults={'name': 'Available', 'type': 'time_slot'}
    )
    org, _ = Organization.objects.get_or_create(
        code='TESTORG2',
        defaults={'name': 'Test Organization 2', 'external_id': 'TEST_EXT_2', 'email': 'test2@example.com'}
    )
    user, _ = User.objects.get_or_create(username='testuser', defaults={'is_superuser': True, 'is_staff': True})
    if not user.is_superuser:
        user.is_superuser = True
        user.is_staff = True
        user.save()
    
    # Clean up
    TimeSlot.objects.filter(slot_name__startswith="Test Toggle").delete()
    
    # 1. Create a base active slot
    base_slot = TimeSlot.objects.create(
        slot_name="Test Toggle Base",
        start_time=time(23, 0),
        end_time=time(23, 30),
        organization=org,
        status=status,
        is_active=True
    )
    
    # 2. Create an inactive slot that overlaps with the base slot
    overlapping_inactive = TimeSlot.objects.create(
        slot_name="Test Toggle Overlap",
        start_time=time(23, 15),
        end_time=time(23, 45),
        organization=org,
        status=status,
        is_active=False
    )
    
    # 3. Try to toggle the overlapping slot to active via the viewset action
    print(f"Attempting to toggle slot {overlapping_inactive.id} to active...")
    factory = APIRequestFactory()
    view = TimeSlotViewSet.as_view({'patch': 'toggle_active'})
    
    # Simulate the toggle_active action
    request = factory.patch(f'/api/timeslots/{overlapping_inactive.id}/toggle_active/')
    force_authenticate(request, user=user)
    
    # We need to set the organization on the request because of TenantViewSetMixin
    request.organization = org
    
    response = view(request, pk=overlapping_inactive.pk)
    
    if response.status_code == 400:
        print(f"SUCCESS: Caught overlap during toggle. Response: {response.data}")
    elif response.status_code == 200:
        print("FAIL: Toggle succeeded despite overlap")
    else:
        print(f"ERROR: Unexpected status code {response.status_code}. Data: {response.data}")

    # Clean up
    TimeSlot.objects.filter(slot_name__startswith="Test Toggle").delete()
    print("Tests completed.")

if __name__ == "__main__":
    test_toggle_active_validation()
