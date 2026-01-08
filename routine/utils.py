# G:\routine\routineapi\routine\utils.py

from django import db
from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from io import BytesIO
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response

from routine.models import Routine
from routine.serializers import RoutineListSerializer
from timeslot.models import TimeSlot
from days.models import Day # Import Day model

def generate_routine_pdf(routine_slug):
    try:
        routine = get_object_or_404(Routine, slug=routine_slug)
    except Exception: # Catching generic Exception for get_object_or_404 not found
        return Response({'error': 'Routine not found'}, status=status.HTTP_404_NOT_FOUND)

    # Fetch related data for the routine
    serializer = RoutineListSerializer(routine)
    routine_data_for_template_raw = serializer.data

    # Fetch days and timeslots from DB, similar to frontend's fetchStaticData
    all_days_db = Day.objects.select_related('status').all()
    all_timeslots_db = TimeSlot.objects.select_related('status').all().order_by('start_time')

    template_routine_data = {
        'department': routine_data_for_template_raw['department'],
        'year': routine_data_for_template_raw['year'],
        'batch': routine_data_for_template_raw['batch'],
        'semester': routine_data_for_template_raw['semester'],
        'name': routine_data_for_template_raw['name'],
        'routine_year': routine_data_for_template_raw['routine_year'],
        'effective_from': routine_data_for_template_raw['effective_from'],
        'all_teachers': routine_data_for_template_raw['all_teachers'],
        'all_courses': routine_data_for_template_raw['all_courses'],
        'days': []
    }

    # Prepare timeslots for the template
    template_routine_data['timeslots'] = [{
        'slot_name': ts.slot_name,
        'start_time': ts.start_time.strftime('%H:%M:%S'),
        'end_time': ts.end_time.strftime('%H:%M:%S'),
        'id': ts.id,
        'status': {'title': ts.status.title, 'slug': ts.status.slug} if ts.status else {'title': "Available", 'slug': "available"},
        'slug': ts.slug,
    } for ts in all_timeslots_db]

    # Replicate the day and slot construction logic
    for day_obj in all_days_db:
        day_slots = []
        for timeslot_obj in all_timeslots_db:
            # Find the routine entry for this day and timeslot
            entry = next((
                rd for rd in routine_data_for_template_raw['routine_data']
                if rd['time_slot'] == timeslot_obj.id and rd['day_of_week'] == day_obj.id
            ), None)

            course = entry['course'] if entry else None
            teacher = entry['teacher'] if entry else None
            room = entry['room'] if entry else None
            
            slot_type = "empty"
            content = ""
            if entry and entry['status']['slug'] != 'hidden-routine_data':
                slot_type = "Available"
            elif timeslot_obj.status and 'break-time_slot' in timeslot_obj.status.slug:
                slot_type = "break"
                content = timeslot_obj.slot_name

            day_slots.append({
                'slotIndex': timeslot_obj.slot_name,
                'type': slot_type,
                'content': content,
                'course': {
                    'code': course['course_code'],
                    'name': course['name'],
                    'credit_hours': course['credit_hours']
                } if course else None,
                'teacher': {
                    'first_name': teacher['first_name'],
                    'last_name': teacher['last_name'],
                    'code': teacher['teacher_code']
                } if teacher else None,
                'room': {
                    'room_number': room['room_number']
                } if room else None,
                'colspan': int(float(course['credit_hours'])) if course and course['credit_hours'] else 1,
                'id': timeslot_obj.id,
                'start_time': timeslot_obj.start_time.strftime('%H:%M:%S'),
                'end_time': timeslot_obj.end_time.strftime('%H:%M:%S'),
            })
        
        # Apply simplified slotColspan logic: mark subsequent slots as hidden
        final_day_slots = []
        i = 0
        while i < len(day_slots):
            current_slot = day_slots[i]
            colspan = current_slot['colspan'] if current_slot['type'] == 'Available' else 1
            # if current_slot['type'] == 'break' or current_slot['type'] == 'hidden':
            #     final_day_slots.append(current_slot)
            #     i += 1
            #     continue
            # if(day_obj.id == 4):
                # print('current_slot',current_slot)
            final_day_slots.append(current_slot)
            if colspan > 1:
                end = 0
                for j in range(1, colspan):
                    if i + j < len(day_slots):
                        if day_slots[i+j]['type'] != 'break':
                            day_slots[i+j]['type'] = 'hidden'
                            final_day_slots.append(day_slots[i+j])
                        else:
                            current_slot['colspan'] = j
                            final_day_slots.append(day_slots[i+j])
                            if(j+1 < colspan):
                                final_day_slots.append({**current_slot, 'type': 'Available', 'colspan': colspan - j, 'slotIndex': day_slots[i+j+1]['slotIndex'], 'id': day_slots[i+j+1]['id'], 'start_time': day_slots[i+j+1]['start_time'], 'end_time': day_slots[i+j+1]['end_time']})
                                for k in range(j + 1, colspan):
                                    if k < len(day_slots):
                                        day_slots[i+j+k]['type'] = 'hidden'
                                        if(day_obj.id == 4):
                                            print('when colspan', day_slots[i+j+k])
                                        # final_day_slots.append(day_slots[i+j+k])
                            else:
                                day_slots[i+j+1] = {**current_slot, 'type': 'Available', 'colspan': colspan - j, 'slotIndex': day_slots[i+j+1]['slotIndex'], 'id': day_slots[i+j+1]['id'], 'start_time': day_slots[i+j+1]['start_time'], 'end_time': day_slots[i+j+1]['end_time']}
                            end = 1
                            break
                    if(end == 1):
                        break
                        # print(final_day_slots)  
            i += colspan
            if(current_slot['id'] == 8 and day_obj.id == 4):
                print('final_day_slots intermediate', i)
            #     return Response({'debug 1': final_day_slots}, status=status.HTTP_200_OK) #//TODO: test there is a break time slot
            # print(current_slot)
        # if(day_obj.id == 4):
        #     return Response({'final_day_slots 4': final_day_slots}, status=status.HTTP_200_OK)
        template_routine_data['days'].append({
            'day': day_obj.name,
            'status': {'slug': day_obj.status.slug, 'title': day_obj.status.title} if day_obj.status else {'slug': 'available-day', 'title': 'Available'},
            'id': day_obj.id,
            'slots': final_day_slots,
        })
        
    # return Response({'routine': template_routine_data}, status=status.HTTP_200_OK)
    # Render HTML template
    html_string = render_to_string('routine_pdf.html', {'routine': template_routine_data})

    # Generate PDF using xhtml2pdf
    result_file = BytesIO()
    pisa_status = pisa.CreatePDF(
        html_string,                # the HTML to convert
        dest=result_file)           # file handle to receive result

    if pisa_status.err:
        return Response({'error': 'Failed to generate PDF'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    response = HttpResponse(result_file.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="routine_{routine_slug}.pdf"'
    return response