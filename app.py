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
    

if __name__ == "__main__":
    app.run(debug=True)