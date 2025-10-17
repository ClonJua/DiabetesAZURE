from flask import Flask, render_template, request
import urllib.request
import json

app = Flask(__name__)

URL = "http://96d06f2f-cc28-401b-acf3-7fbf3c06b4e8.westus3.azurecontainer.io/score"
API_KEY = "HVfZxxwcmHD7c5KWyjvkPN6whiCWalH8"

@app.route("/", methods=["GET", "POST"])
def index():
    probabilidad = None
    error = None
    if request.method == "POST":
        try:
            # Capturar valores
            data = {
                "Inputs": {
                    "WebServiceInput0": [
                        {
                            "GenHlth": int(request.form["GenHlth"]),
                            "HighBP": int(request.form["HighBP"]),
                            "BMI": float(request.form["BMI"]),
                            "DiffWalk": int(request.form["DiffWalk"]),
                            "HighChol": int(request.form["HighChol"]),
                            "Age": int(request.form["Age"]),
                            "HeartDiseaseorAttack": int(request.form["HeartDiseaseorAttack"]),
                            "PhysHlth": int(request.form["PhysHlth"]),
                            "Stroke": int(request.form["Stroke"]),
                            "MentHlth": int(request.form["MentHlth"]),
                            "PhysActivity": int(request.form["PhysActivity"]),
                            "Education": int(request.form["Education"]),
                            "Income": int(request.form["Income"])
                        }
                    ]
                }
            }

            body = str.encode(json.dumps(data))
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Authorization": f"Bearer {API_KEY}"
            }

            req = urllib.request.Request(URL, body, headers)
            response = urllib.request.urlopen(req)
            result = response.read().decode("utf-8")

            resultado_json = json.loads(result)

            # ⚠️ Ajusta según el formato de salida de tu endpoint
            probabilidad = resultado_json.get("Results", {}).get("WebServiceOutput0", [{}])[0].get("Scored Probabilities", 0)
            probabilidad = round(probabilidad * 100, 2)

        except Exception as e:
            error = str(e)

    return render_template("index.html", probabilidad=probabilidad, error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

