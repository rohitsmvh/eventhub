from rest_framework.routers import DefaultRouter
from events.views.event_view import EventViewSet
from events.views.reservation_view import ReservationViewSet

router = DefaultRouter(trailing_slash=False)
router.register("events", viewset=EventViewSet, basename="event")
router.register("reservations", viewset=ReservationViewSet, basename="reservation")

urlpatterns = router.urls
