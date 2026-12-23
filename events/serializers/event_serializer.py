from rest_framework import serializers, status
from rest_framework.response import Response

from events.models import Event
from events.constants import Event_Response_Message

""" Event serializer"""


class EventSerializer(serializers.ModelSerializer):

    reservations_count = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "venue",
            "date",
            "total_seats",
            "available_seats",
            "status",
            "created_at",
            "reservations_count",
        ]

        ready_only_fields = ["id", "created_at"]
        extra_kwargs = {"available_seats": {"required": False}}

    def get_reservations_count(self, obj):
        return obj.reservations.filter(status="confirmed").count()

    def validate(self, data):

        if data.get("available_seats", 0) > data.get("total_seats", 0):

            raise serializers.ValidationError(
                Event_Response_Message.Available_Seats_Cannot_Exceed
            )

        return data

    def create(self):
        if self.validated_data != None:
            Event.objects.create(**self.validated_data)

    def update(self, instance):

        new_total_seats = self.validated_data.get("total_seats", instance.total_seats)
        confirmed_count = self.get_reservations_count(instance)

        instance.title = self.validated_data.get(Event.title.field.name, instance.title)
        instance.venue = self.validated_data.get(Event.venue.field.name, instance.venue)
        instance.date = self.validated_data.get(Event.date.field.name, instance.date)
        instance.total_seats = new_total_seats
        instance.available_seats = new_total_seats - confirmed_count

        Event.save(instance)

    def delete(self, instance):
        Event.delete(self.instance)
