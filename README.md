# Workout API

## Description
This is a Flask REST API for managing workouts and exercises.  
Users can create workouts, create exercises, and link exercises to workouts.

## Installation

1. Clone the repository:
```
git clone <your-repo-link>
cd workout-api
```

2. Create virtual environment:
```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:
```
pip install flask flask-sqlalchemy flask-migrate marshmallow
```

4. Run migrations:
```
python -m flask db init
python -m flask db migrate -m "initial"
python -m flask db upgrade
```

5. Seed database:
```
python seed.py
```

## Running the App

```
python app.py
```

Server runs at:
```
http://127.0.0.1:5000
```

## Endpoints

### Workouts
- GET /workouts
- GET /workouts/<id>
- POST /workouts
- DELETE /workouts/<id>

### Exercises
- GET /exercises
- GET /exercises/<id>
- POST /exercises
- DELETE /exercises/<id>

### Relationship
- POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises

## Features
- Model validations
- Schema validations
- Database relationships
- RESTful API design
