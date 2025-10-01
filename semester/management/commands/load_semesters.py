from django.core.management.base import BaseCommand
from django.utils.text import slugify
from semester.models import Semester

class Command(BaseCommand):
    help = 'Loads default semester data from migration 0002.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Loading default semesters...'))

        semesters_to_load = ['1st', '2nd']
        count = 0

        for sem_title in semesters_to_load:
            obj, created = Semester.objects.get_or_create(
                title=sem_title,
                defaults={'slug': slugify(sem_title)}
            )
            if created:
                count += 1
                self.stdout.write(self.style.SUCCESS(f'Successfully created Semester: "{obj.title}"'))
            else:
                self.stdout.write(self.style.WARNING(f'Semester "{obj.title}" already exists.'))

        self.stdout.write(self.style.SUCCESS(f'Process complete. {count} new semesters created.'))
