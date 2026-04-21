from app import app
from models import db, Workout, Exercise, WorkoutExercise
from datetime import date

with app.app_context():
    print("Seeding database...")

    # Clear existing data
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Create workouts
    w1 = Workout(date=date.today(), duration_minutes=45, notes="Leg day")
    w2 = Workout(date=date.today(), duration_minutes=30, notes="Quick cardio")

    # Create exercises
    e1 = Exercise(name="Squats", category="Strength", equipment_needed=False)
    e2 = Exercise(name="Running", category="Cardio", equipment_needed=False)

    # Link them
    we1 = WorkoutExercise(workout=w1, exercise=e1, sets=3, reps=12)
    we2 = WorkoutExercise(workout=w2, exercise=e2, duration_seconds=600)

    db.session.add_all([w1, w2, e1, e2, we1, we2])
    db.session.commit()

    print("Done seeding!")