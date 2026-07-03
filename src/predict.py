import pickle

with open("../model/model.pkl", "rb") as file:
    model = pickle.load(file)

study_hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance: "))
prev_score = float(input("Enter previous score: "))

student = [[study_hours, attendance, prev_score]]

prediction = model.predict(student)

print("Predicted Final Score:", round(prediction[0], 2))