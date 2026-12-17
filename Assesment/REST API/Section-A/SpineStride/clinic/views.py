from django.shortcuts import render, redirect
from .models import Patient, Appointment
from  .pricing import calculate_total, InvalidBookingError, log_booking

def home(request):
    return render(request, 'clinic/home.html')


def register_patient(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        address = request.POST.get('address')

        Patient.objects.create(
            name=name,
            mobile=mobile,
            email=email,
            address=address
        )

        return redirect('home')

    return render(request, 'clinic/register.html')


def book_appointment(request):

    patients = Patient.objects.all()

    if request.method == 'POST':

        try:
            patient_id = request.POST.get('patient')
            rehab_type = request.POST.get('rehab_type')
            service_id = int(request.POST.get('service_id'))
            sessions = int(request.POST.get('sessions'))
            appointment_date = request.POST.get('appointment_date')
            home_visit = request.POST.get('home_visit') == 'yes'

            service_rehab = {
                101: 'pain',
                102: 'pain',
                103: 'sports',
                104: 'sports',
                105: 'post_surgery',
                106: 'post_surgery'
            }

            if service_rehab.get(service_id) != rehab_type:
                raise InvalidBookingError("Invalid service selected")

            total = calculate_total(
                rehab_type,
                sessions,
                home_visit
            )

            patient = Patient.objects.get(id=patient_id)

            appointment = Appointment.objects.create(
                patient=patient,
                rehab_type=rehab_type,
                service_id=service_id,
                sessions=sessions,
                home_visit=home_visit,
                appointment_date=appointment_date,
                total_amount=total
            )

            log_booking(
                f"Appointment booked: {patient.name}, Rs. {total}"
            )

            return render(
                request,
                'clinic/booking_success.html',
                {'appointment': appointment}
            )

        except (InvalidBookingError, ValueError, Patient.DoesNotExist) as e:
            return render(request, 'clinic/booking.html', {
                'patients': patients,
                'error': str(e)
            })

    return render(request, 'clinic/booking.html', {
        'patients': patients
    })