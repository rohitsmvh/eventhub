from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators  import action
from django.db import transaction

from events.models import Event, Reservation
from events.serializers.reservation_serializer import ReservationSerializer
from events.constants import Reservation_Response_Message


class ReservationViewSet(ModelViewSet):

    serializer_class = ReservationSerializer

    """ get query set"""

    def get_queryset(self):

        queryset = Reservation.objects.all()

        # get event_id and apply to filter if not none
        event_id = self.request.query_params.get("event_id")

        if event_id:
            queryset.filter(event_id=event_id)

        return queryset

    """get all reservation list"""

    def list(self, request, *args, **kwargs):

        serializer = self.serializer(self.get_queryset(), many=True)
        data = serializer.data
        return Response(data=data, status=status.HTTP_200_OK)

    def create(self, request, *args, **kwargs):
        payload = request.data
        serializer = self.get_serializer(data=payload)

        # 1. Check if validation failed
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            # 1. Get the validated Event object and lock the row
            # (If your model still uses name="fk_reservation_event", replace "event" with "fk_reservation_event")
            event_obj = serializer.validated_data["event"]
            event = Event.objects.select_for_update().get(pk=event_obj.pk)
            seats_reserved = serializer.validated_data["seats_reserved"]

         

            # 2. Verify available seats inside the lock
            if seats_reserved > event.available_seats:
                return Response(
                    {
                        "seats_reserved": f"Only {event.available_seats} seat(s) available."
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            reservation = Reservation.objects.create(
                            event=event,
                            attendee_name=serializer.validated_data["attendee_name"],
                            attendee_email=serializer.validated_data["attendee_email"],
                            seats_reserved=serializer.validated_data["seats_reserved"],
                        )
            # 3. Deduct seats from the Event
            event.available_seats -= seats_reserved
            event.save()

            # 5. Return the created reservation (only access serializer.data AFTER serializer.save())
            return Response({"message":reservation.__str__()}, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
    
    def retrieve(self, request, *args, **kwargs):
        try:
            reservation = self.get_object();
            serializer = self.get_serializer(reservation)
            return Response(serializer.data)

        except Exception as e:
            return Response({"error": str(e)}, status=400)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        reservation = self.get_object()

        if reservation.status == 'cancelled':

            return Response({'error': 'Already cancelled.'}, status=400)

        reservation.event.available_seats += reservation.seats_reserved

        reservation.event.save()

        reservation.status = 'cancelled'

        reservation.save()

        return Response(self.get_serializer(reservation).data)