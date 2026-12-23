from django.db import models
from events.models import Event
from events.constants import RESERVATION_STATUS_CHOICE, DEFAULT_RESERVATION_STATUS


class Reservation(models.Model):
   
    event  = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='reservations' ,default=0)
    attendee_name = models.CharField(max_length=200)
    attendee_email = models.EmailField()
    seats_reserved = models.PositiveBigIntegerField()
    status = models.CharField(
        max_length=20,
        choices=RESERVATION_STATUS_CHOICE.choices,
        default=DEFAULT_RESERVATION_STATUS,
    )

    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"{self.attendee_name} - {self.event.title} ({self.seats_reserved} seats)"


    class Meta:
        ordering = ['-created_at']