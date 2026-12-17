
from pricing import (
    calculate_total,
    validate_patient_name,
    validate_mobile,
    InvalidBookingError,
    log_booking
)

try:

    name = input("Enter Patient Name: ")
    mobile = input("Enter Mobile Number: ")

    if not validate_patient_name(name):
        raise InvalidBookingError("Invalid patient name")

    if not validate_mobile(mobile):
        raise InvalidBookingError("Invalid mobile number")

    print("\n----- REHAB TYPES -----")
    print("1. Pain Relief")
    print("2. Sports Rehab")
    print("3. Post Surgery")

    choice = int(input("Select Rehab Type: "))

    if choice == 1:
        rehab_type = "pain"

    elif choice == 2:
        rehab_type = "sports"

    elif choice == 3:
        rehab_type = "post_surgery"

    else:
        raise InvalidBookingError("Invalid choice")

    sessions = int(input("Enter Sessions: "))

    home = input("Home Visit? (yes/no): ").lower()

    if home not in ["yes", "no"]:
        raise InvalidBookingError("Invalid home visit choice")

    home_visit = home == "yes"

    total = calculate_total(
        rehab_type,
        sessions,
        home_visit
    )

    print("\n----- BOOKING DETAILS -----")

    print("Patient Name:", name)
    print("Mobile:", mobile)
    print("Rehab Type:", rehab_type)
    print("Sessions:", sessions)
    print("Total Amount: Rs.", total)

    log_booking(
        f"Booking successful: {name}, {rehab_type}, Rs. {total}"
    )

except InvalidBookingError as e:

    print("Error:", e)
    log_booking(f"Booking error: {e}")

except ValueError:

    print("Please enter valid input")

finally:

    print("\nThank you for using Spine & Stride Physio")
