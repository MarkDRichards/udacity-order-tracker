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



> GET:  /api/orders                          - Retrieves all orders, can include status= as a param for filtering  
> POST: /api/orders                          - Creates an order in the system  
> GET:  /api/orders/<string:order_id>        - retreives a specific order by ID  
> PUT:  /api/orders/<string:order_id>/status - Updates the status of a specific Order ID  

### Design Tradeoffs
1. One trade in the application design was the orders/ GET method.  Having a parameter of status feels wrong to me, it should be a different method.  However since the front end was written by someone else, I had to implement it this way.  
2. Also, I would have never used Python for this.  I am an expert in multiple other languages and have never needed dor wanted to use Python.  Having to learn the archane syntax of an old language is a ridiculous requirement.  If this is meant to teach modern programnming techniques, it should be in a modern language.


## Testing
The testing approach here is using TDD to terst the backend, and all paths through the code
So each possible outcome should be tested.  For instance, if an invalid value can cause an error
there should be a specific test for that error outcome as well as one for the happy path

Testing is done by going to the "starter" folder and executing PYTEST with this command:

> python -m pytest -v -s

### Testing Insight
The requirements made testing difficult because of the way the MOCK storage was setup.  When I've done other real world TDD projects, the mock storage would actually temporarily store data during the test run.  Thus you could use Add order first, then List Orders to check if the list method worked properly.  But with the chosen mock, you instead have to tell the mock what to return, then call the list method.  This is a very bad design, because you aren't truly testing the code end to end.  The data in the add method could be stored incorrectly for the List method, but with this method you'd never know that. This is not something we should be teaching.