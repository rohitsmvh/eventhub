from events.models import Event, Reservation

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

from events.serializers.event_serializer import EventSerializer
from events.constants import Event_Response_Message


class EventViewSet(ModelViewSet):

    serializer = EventSerializer

    """get query set """

    def get_queryset(self):

        queryset = Event.objects.all()

        # get status and venue parameter
        status_param = self.request.query_params.get("status")
        venue_param = self.request.query_params.get("venue")

        if status_param:
            queryset = queryset.filter(status=status_param)

        if venue_param:
            queryset = queryset.filter(venue_icontains=venue_param)

        return queryset

    """
    create new upcoming events
    """

    def create(self, request, *args, **kwargs):

        # create request data copy
        data = request.data.copy()

        # set available seats default to total_seats
        if not data.get(Event.available_seats.field.name, None):

            data[Event.available_seats.field.name] = data.get(
                Event.total_seats.field.name
            )

        # set serializer
        serializer = self.serializer(data=data)

        # validate serilized data
        if not serializer.is_valid(raise_exception=False):
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # create new upcoming events
        serializer.create()

        return Response({"message":"event created"}, status=status.HTTP_201_CREATED)

    """ create new event """

    @action(detail=False, methods=["post"], url_path="new-event")
    def new_event(self, request):
        self.create()

    """ get events list"""

    def list(self, request, *args, **kwargs):
        try:

            queryset = self.get_queryset()
            serializer = self.serializer(queryset, many=True)
            return Response(data=serializer.data, status=status.HTTP_200_OK)

        except Exception as exc:
            return Response(
                data={"detail": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    """ update event details"""

    def update(self, request, pk: int):
        try:
            payload = request.data

            instance = Event.objects.filter(id=pk).first()

            if not instance:
                return Response(
                    {"error": Event_Response_Message.Event_Not_Nound},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # set serializer
            serializer = self.serializer(instance, data=request.data)

            # validate serializer
            if not serializer.is_valid(raise_exception=False):
                return Response(self.errors, status=status.HTTP_400_BAD_REQUEST)

            serializer.update(instance=instance)

            return Response(
                {"message": Event_Response_Message.Event_Details_Updated},
                status=status.HTTP_200_OK,
            )

        except Exception as exc:
            return Response(
                data={"detail": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def destroy(self, request, pk: int):
        # get event object
        instance = Event.objects.filter(id=pk).first()

        if not instance:
            return Response(
                {"error": Event_Response_Message.Event_Not_Nound},
                status=status.HTTP_400_BAD_REQUEST,
            )

        instance.delete()

        return Response(
            {"message": Event_Response_Message.Event_Details_Updated},
            status=status.HTTP_200_OK,
        )
