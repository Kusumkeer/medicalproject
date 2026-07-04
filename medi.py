'''from flask import Flask, render_template, request
import joblib

model = joblib.load("model\medical_model.joblib")

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    gender = int(request.form['gender'])
    smoking = int(request.form['smoking'])
    alcohol = int(request.form['alcohol'])
    physical_activity = int(request.form['physical_activity'])
    family_history = int(request.form['family_history'])

    age = float(request.form['age'])
    bmi = float(request.form['bmi'])
    blood_pressure = float(request.form['blood_pressure'])
    glucose_level = float(request.form['glucose_level'])
    cholesterol = float(request.form['cholesterol'])
    heart_rate = float(request.form['heart_rate'])

    data = [[
        gender,
        smoking,
        alcohol,
        physical_activity,
        family_history,
        age,
        bmi,
        blood_pressure,
        glucose_level,
        cholesterol,
        heart_rate
    ]]

    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Disease Detected"
    else:
        result = "No Disease Detected"

    return render_template("result.html", prediction=result)


if __name__ == "__main__":
    app.run(debug=True)'''
from flask import Flask, render_template, request
import joblib

model = joblib.load("model/medical_model.joblib")

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    gender = int(request.form['gender'])
    smoking = int(request.form['smoking'])
    alcohol = int(request.form['alcohol'])
    physical_activity = int(request.form['physical_activity'])
    family_history = int(request.form['family_history'])

    age = float(request.form['age'])
    bmi = float(request.form['bmi'])
    blood_pressure = float(request.form['blood_pressure'])
    glucose_level = float(request.form['glucose_level'])
    cholesterol = float(request.form['cholesterol'])
    heart_rate = float(request.form['heart_rate'])

    data = [[
        gender,
        smoking,
        alcohol,
        physical_activity,
        family_history,
        age,
        bmi,
        blood_pressure,
        glucose_level,
        cholesterol,
        heart_rate
    ]]

    prediction = model.predict(data)

    if prediction[0] == 1:

        result = "Disease Detected"

        # Demo ke liye simple rules
        if glucose_level > 180:
            disease = "Diabetes"
            doctor = "Dr. Amit Sharma"
            department = "Diabetologist"

        elif blood_pressure > 140:
            disease = "Hypertension"
            doctor = "Dr. Rajesh Singh"
            department = "Cardiologist"

        elif cholesterol > 240:
            disease = "Heart Disease"
            doctor = "Dr. Priya Verma"
            department = "Cardiologist"

        else:
            disease = "General Health Problem"
            doctor = "Dr. Neha Gupta"
            department = "General Physician"

    else:

        result = "No Disease Detected"
        disease = "Healthy"
        doctor = "No Doctor Required"
        department = "-"

    return render_template(
        "result.html",
        prediction=result,
        disease=disease,
        doctor=doctor,
        department=department
    )


if __name__ == "__main__":
    app.run(debug=True)