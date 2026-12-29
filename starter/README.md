# Udatracker Starter Code

This directory contains the starter code for the Udatracker project. The initial structure of directories and files is described below.

```
.
├── backend
│   ├── __init__.py
│   ├── app.py
│   ├── in_memory_storage.py
│   ├── order_tracker.py
│   ├── requirements.txt
│   └── tests
│       ├── __init__.py
│       ├── test_api.py
│       └── test_order_tracker.py
├── frontend
│   ├── css
│   │   └── style.css
│   ├── index.html
│   └── js
│       └── script.js
├── pytest.ini
└── README.md
```

# Udatracker with Test-Driven Development (TDD)

## Design Choices
The application is written in Python, and uses mostly restful methods to implement a simple order
tracking application.  All parameters should be validated, and errors thrown if they are invaled, and a 400
status is returned.  On successful actions a 200 status is returned.  
All data sent and received is in JSON format


GET:  /api/orders                          - Retrieves all orders, can include status= as a param for filtering
POST: /api/orders                          - Creates an order in the system
GET:  /api/orders/<string:order_id>        - retreives a specific order by ID
PUT:  /api/orders/<string:order_id>/status - Updates the status of a specific Order ID



## Testing
The testing approach here is using TDD to terst the backend, and all paths through the code
So each possible outcome should be tested.  For instance, if an invalid value can cause an error
there should be a specific test for that error outcome as well as one for the happy path

Testing is done by going to the "starter" folder and executing PYTEST with this command:

python -m pytest -v -s