from datetime import date
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from api.models import Slot


class Command(BaseCommand):
    help = "Add the six case-study slots and staff_demo account."

    def handle(self, *args, **options):
        slots = [
            (1, "Flu Morning", 1, date(2027, 1, 11), 6),
            (2, "Child Vaccines AM", 2, date(2027, 1, 11), 5),
            (3, "Travel Clinic", 3, date(2027, 1, 12), 8),
            (4, "Flu Evening", 1, date(2027, 1, 10), 10),
            (5, "Child Vaccines PM", 2, date(2027, 1, 13), 4),
            (6, "Travel Clinic Plus", 3, date(2027, 1, 14), 6),
        ]

        for slot_id, title, slot_type, slot_date, seats in slots:
            Slot.objects.update_or_create(
                id=slot_id,
                defaults={
                    "title": title,
                    "type": slot_type,
                    "date": slot_date,
                    "seats": seats,
                },
            )

        User = get_user_model()
        user, created = User.objects.get_or_create(
            username="staff_demo",
            defaults={"is_staff": True, "is_active": True},
        )
        user.is_staff = True
        user.is_active = True
        user.set_password("Suraksha@123")
        user.save()

        self.stdout.write(self.style.SUCCESS(
            "Seed slots added. Login: staff_demo / Suraksha@123"
        ))
