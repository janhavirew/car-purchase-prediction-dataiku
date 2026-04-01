import dataiku
import pandas as pd
from flask import request, jsonify

@app.route("/predict")
def predict():
    age = float(request.args.get("age"))
    salary = float(request.args.get("salary"))

    model = dataiku.Model("Predict Purchased (binary)").get_predictor()

    df = pd.DataFrame({
        "Age": [age],
        "EstimatedSalary": [salary]
    })

    prediction = model.predict(df)

    if prediction[0] == 1:
        result = "Customer will Purchase"
    else:
        result = "Customer will NOT Purchase"

    return jsonify({"result": result})