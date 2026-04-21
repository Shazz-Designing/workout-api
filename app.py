from flask import Flask, request, jsonify
from flask_migrate import Migrate
from models import db, Workout, Exercise, WorkoutExercise
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()

    result = []
    for w in workouts:
        result.append({
            "id": w.id,
            "date": str(w.date),
            "duration_minutes": w.duration_minutes,
            "notes": w.notes
        })

    return jsonify(result), 200


@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    return jsonify({
        "id": workout.id,
        "date": str(workout.date),
        "duration_minutes": workout.duration_minutes,
        "notes": workout.notes
    }), 200


@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()

    try:
        date_obj = datetime.strptime(data['date'], "%Y-%m-%d").date()

        new_workout = Workout(
            date=date_obj,
            duration_minutes=data['duration_minutes'],
            notes=data.get('notes')
        )

        db.session.add(new_workout)
        db.session.commit()

        return jsonify({"message": "Workout created"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({"message": "Workout deleted"}), 200

@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()

    result = []
    for e in exercises:
        result.append({
            "id": e.id,
            "name": e.name,
            "category": e.category,
            "equipment_needed": e.equipment_needed
        })

    return jsonify(result), 200

@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    return jsonify({
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed
    }), 200

@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()

    try:
        new_exercise = Exercise(
            name=data['name'],
            category=data['category'],
            equipment_needed=data.get('equipment_needed', False)
        )

        db.session.add(new_exercise)
        db.session.commit()

        return jsonify({"message": "Exercise created"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400
    

@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({"message": "Exercise deleted"}), 200

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    data = request.get_json()

    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:
        return jsonify({"error": "Workout or Exercise not found"}), 404

    try:
        new_entry = WorkoutExercise(
            workout=workout,
            exercise=exercise,
            sets=data.get('sets'),
            reps=data.get('reps'),
            duration_seconds=data.get('duration_seconds')
        )

        db.session.add(new_entry)
        db.session.commit()

        return jsonify({"message": "Exercise added to workout"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400
    

if __name__ == "__main__":
    app.run(debug=True)