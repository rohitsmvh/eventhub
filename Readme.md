clone the git repository

#add venv (devtrack)
python3 -m venv venv

#activate virtual environment 
source /venv/Scripts/activate

#for visual code
source /venv/Scripts/Activate.ps1

#install python package
pip install -r requirements.txt

#run command to start server
python3 manage.py runserver

#create event

    method:POST
    http://127.0.0.1:8000/api/events
    #success 
    {

    "title": "PyCon India 2025",

    "venue": "NIMHANS Convention Centre, Bangalore",

    "date": "2025-09-20",

    "total_seats": 500,

    "available_seats": 500,

    "status": "upcoming"

    }
    #failure 
    {
         "title": "",

        "venue": "NIMHANS Convention Centre, Bangalore",

        "date": "2025-09-20",

        "total_seats": 500,

        "available_seats": 500,

        "status": "upcoming"
    }

#get events by id
    #success
    method:GET
    http://127.0.0.1:8000/api/events/1

    #failure
    method:GET
    http://127.0.0.1:8000/api/events/0

#get events list
    method:GET
    http://127.0.0.1:8000/api/events/

#Create Reservation
    method: POST
    http://127.0.0.1:8000/api/reservations/
    
    #success
    {
        "event": 1,

        "attendee_name": "Priya Sharma",

        "attendee_email": "priya@example.com",

        "seats_reserved": 2
    }

    #failuer
    {
        "event": 0,

        "attendee_name": "Priya Sharma",

        "attendee_email": "priya@example.com",

        "seats_reserved": 0
    }

#get reservation by id
    method: GET
    #success
    http://127.0.0.1:8000/api/reservations/1
    
    #failuer
    http://127.0.0.1:8000/api/reservations/0

#get reservation list

#get reservation by event_id
    #success
    method: GET 
    http://127.0.0.1:8000/api/reservations/event_id=1

    #failuer
    method: GET 
     http://127.0.0.1:8000/api/reservations/event_id=0
    
#cancel reservation
    #success
    method: Post 
    http://127.0.0.1:8000/api/reservations/1/cancel

    #failuer
    method: Post 
      http://127.0.0.1:8000/api/reservations/0/cancel