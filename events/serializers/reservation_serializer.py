from rest_framework import serializers, status, response
from events.models import Reservation, Event
from events.constants import (
    EVENT_STATUS_CHOICE,
    Reservation_Response_Message,
    Event_Response_Message,
)


class ReservationSerializer(serializers.ModelSerializer):
   
    
    class Meta:
        model = Reservation
        fields = [
            "id",
            "event",
            "attendee_name",
            "attendee_email",
            "seats_reserved",
            "status",
            "created_at",
        ]
        read_only_fields = ["status", "created"]


""" validate reserved seat value"""


def validate_seats_reserved(self, value):

    if value < 1:
        raise serializers.ValidationError("Must Reserve at least 1 seat.")


def validate(self,data):

    event = self.data.get("event")

    if event.status not in (EVENT_STATUS_CHOICE.UPCOMING, EVENT_STATUS_CHOICE.ONGOING):
        raise serializers.ValidationError(
            f"Only {event.available_seats} seat(s) available."
        )

    return self.data
