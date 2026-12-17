
from django.db import models


class Patient(models.Model):

    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Appointment(models.Model):

    REHAB_CHOICES = [
        ('pain', 'Pain Relief'),
        ('sports', 'Sports Rehab'),
        ('post_surgery', 'Post Surgery'),
    ]

    SERVICE_CHOICES = [
        (101, 'Neck & Back Relief'),
        (102, 'Shoulder Relief'),
        (103, 'Cricket Injury Rehab'),
        (104, 'Runner Knee Rehab'),
        (105, 'Knee Replacement Rehab'),
        (106, 'Fracture Rehab'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE
    )

    rehab_type = models.CharField(
        max_length=20,
        choices=REHAB_CHOICES
    )

    service_id = models.IntegerField(
        choices=SERVICE_CHOICES
    )

    sessions = models.PositiveIntegerField()
    home_visit = models.BooleanField(default=False)

    appointment_date = models.DateField()

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient.name
