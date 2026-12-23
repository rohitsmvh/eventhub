from django.db import models
from events.constants import EVENT_STATUS_CHOICE, DEFAULT_EVENT_STATUS


class Event(models.Model):

    title = models.CharField(max_length=255)
    venue = models.CharField(max_length=200)
    date = models.DateField()
    total_seats = models.PositiveBigIntegerField()
    available_seats = models.PositiveBigIntegerField()

    status = models.CharField(
        max_length=50, choices=EVENT_STATUS_CHOICE.choices, default=DEFAULT_EVENT_STATUS
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} at {self.venue}"

    class meta:
        ordering = ["date"]
