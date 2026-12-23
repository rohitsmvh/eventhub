from django.db.models.enums import TextChoices


class EVENT_STATUS_CHOICE(TextChoices):
    UPCOMING = "upcoming", "Upcoming"
    ONGOING = "ongoing", "Ongoing"
    COMPLETED = "completed", "Completed"
    CANCELLED = "cancelled", "Cancelled"


class RESERVATION_STATUS_CHOICE(TextChoices):
    CONFIRMED = "confirmed", "Confirmed"
    CANCELLED = "cancelled", "Cancelled"


# default event status
DEFAULT_EVENT_STATUS = EVENT_STATUS_CHOICE.UPCOMING

# reservation default status
DEFAULT_RESERVATION_STATUS = RESERVATION_STATUS_CHOICE.CONFIRMED


class Event_Response_Message:
    Available_Seats_Cannot_Exceed = "available_seats cannot exceed total_seats."
    Event_Not_Nound = " invalid request event not found"
    Event_Details_Updated = "Event details updated"
    Event_Details_Delete = "Event details deleted"

class Reservation_Response_Message:
    pass