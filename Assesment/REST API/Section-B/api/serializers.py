import re
from rest_framework import serializers
from .models import Slot, Booking
from .pricing import calculate_amount


def get_seats_left(slot):
    used_seats = sum(
        booking.qty
        for booking in slot.bookings.filter(status="booked")
    )
    return slot.seats - used_seats


class SlotSerializer(serializers.ModelSerializer):
    seats_left = serializers.SerializerMethodField()

    class Meta:
        model = Slot
        fields = ["id", "title", "type", "date", "seats", "seats_left"]

    def get_seats_left(self, obj):
        return get_seats_left(obj)


class BookingSerializer(serializers.ModelSerializer):
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    seats_left = serializers.SerializerMethodField(read_only=True)
    status = serializers.ChoiceField(
        choices=Booking.STATUS_CHOICES, default="booked", required=False
    )

    class Meta:
        model = Booking
        fields = [
            "id", "slot", "name", "phone", "qty", "home",
            "amount", "status", "seats_left", "created_time"
        ]
        read_only_fields = ["id", "amount", "seats_left", "created_time"]

    def get_seats_left(self, obj):
        return get_seats_left(obj.slot)

    def validate_phone(self, value):
        if not re.fullmatch(r"\d{10}", value):
            raise serializers.ValidationError("Enter a 10-digit mobile number.")
        return value

    def validate_qty(self, value):
        if value < 1:
            raise serializers.ValidationError("Quantity must be 1 or more.")
        return value

    def validate(self, data):
        if self.instance is None:
            slot = data.get("slot")
            qty = data.get("qty", 1)

            if qty > 4:
                raise serializers.ValidationError(
                    "At most 4 people per booking."
                )

            if slot:
                seats_left = get_seats_left(slot)
                if qty > seats_left:
                    raise serializers.ValidationError(
                        f"Only {seats_left} seats left."
                    )
        return data

    def create(self, validated_data):
        slot = validated_data["slot"]
        qty = validated_data["qty"]
        home = validated_data.get("home", False)
        validated_data["amount"] = calculate_amount(slot.type, qty, home)
        validated_data["status"] = "booked"
        return Booking.objects.create(**validated_data)
