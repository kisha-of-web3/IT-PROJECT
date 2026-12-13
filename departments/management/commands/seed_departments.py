from django.core.management.base import BaseCommand

from departments.models import Department

SAMPLE_DEPARTMENTS = [
    {
        "name": "Computer Science",
        "description": "Teaches programming, software engineering, networking and data management.",
        "contact_email": "computerscience@school.edu.ng",
        "contact_phone": "+2348031234567",
    },
    {
        "name": "Accounting",
        "description": "Covers financial reporting, auditing, taxation and management accounting.",
        "contact_email": "accounting@school.edu.ng",
        "contact_phone": "08052345678",
    },
    {
        "name": "Mass Communication",
        "description": "Journalism, broadcasting, public relations and advertising.",
        "contact_email": "masscomm@school.edu.ng",
        "contact_phone": "+2348093456789",
    },
    {
        "name": "Electrical Engineering",
        "description": "Power systems, electronics, control and telecommunications.",
        "contact_email": "eee@school.edu.ng",
        "contact_phone": "07014567890",
    },
    {
        "name": "Human Resources",
        "description": "Staff recruitment, welfare, training and records.",
        "contact_email": "hr@school.edu.ng",
        "contact_phone": "+2348125678901",
    },
]


class Command(BaseCommand):
    help = "Adds a few sample departments for testing and demonstration. Safe to run more than once."

    def handle(self, *args, **options):
        added = 0
        for data in SAMPLE_DEPARTMENTS:
            # Skip any department whose name already exists (ignoring capital letters)
            if Department.objects.filter(name__iexact=data["name"]).exists():
                self.stdout.write(f'Skipped "{data["name"]}" (already exists)')
                continue
            Department.objects.create(**data)
            added += 1
            self.stdout.write(f'Added "{data["name"]}"')
        self.stdout.write(self.style.SUCCESS(f"Done. {added} sample department(s) added."))
