<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>AI Medical Diagnosis Assistant</title>
</head>
<body>
    <h1>Medical Diagnosis Assistant</h1>
    <form id="diagnosis-form">
        <label><input type="checkbox" name="symptom" value="fever"> Fever</label><br>
        <label><input type="checkbox" name="symptom" value="cough"> Cough</label><br>
        <label><input type="checkbox" name="symptom" value="headache"> Headache</label><br>
        <label><input type="checkbox" name="symptom" value="fatigue"> Fatigue</label><br>
        <button type="submit">Get Diagnosis</button>
    </form>
    <h2 id="result"></h2>

    <script>
        document.getElementById("diagnosis-form").onsubmit = async function(e) {
            e.preventDefault();
            let symptoms = [];
            document.querySelectorAll('input[name="symptom"]:checked').forEach((el) => {
                symptoms.push(el.value);
            });

            let res = await fetch("http://127.0.0.1:5000/predict", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ symptoms })
            });
            let data = await res.json();
            document.getElementById("result").innerText = "Prediction: " + data.prediction;
        };
    </script>
</body>
</html>
