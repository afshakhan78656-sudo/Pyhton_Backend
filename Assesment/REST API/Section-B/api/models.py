from django.db import models

class Slot(models.Model):
    SLOT_TYPES = (
        (1, "Flu"),
        (2, "Child Vaccines"),
        (3, "Travel Clinic"),
    )

    title = models.CharField(max_length=100)
    type = models.PositiveSmallIntegerField(choices=SLOT_TYPES)
    date = models.DateField()
    seats = models.PositiveIntegerField()

    def __str__(self):
        return self.title


class Booking(models.Model):
    STATUS_CHOICES = (
        ("booked", "Booked"),
        ("cancelled", "Cancelled"),
    )

    slot = models.ForeignKey(Slot, on_delete=models.CASCADE, related_name="bookings")
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    qty = models.PositiveIntegerField()
    home = models.BooleanField(default=False)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="booked")
    created_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.slot.title}"
