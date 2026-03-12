import plotly.express as px
from flask import Flask, request, render_template
import pandas as pd
import joblib

app = Flask(__name__)
model = joblib.load("battery_health_model_v2.pkl")
rul_model = joblib.load("battery_rul_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        df = pd.read_csv(file)

        summary_df = pd.DataFrame([{
    "avg_voltage": df["voltage"].mean(),
    "avg_current": df["current"].mean(),
    "avg_temperature": df["temperature"].mean(),
    "avg_power": df["power"].mean()
}])
        print(summary_df)

        prediction = model.predict(summary_df)[0]
        predicted_rul = round(rul_model.predict(summary_df)[0], 2)
        max_cycle = 616   # dataset max cycle
        estimated_cycle = int((1 - summary_df["avg_power"].values[0] / 4) * max_cycle)

        health_score = 100 - (estimated_cycle / max_cycle) * 100
        df["health_label"] = prediction
        df["health_score"] = round(health_score, 2)

        fig_voltage = px.line(df, y="voltage", title="Voltage vs Time Step")
        graph_voltage = fig_voltage.to_html(full_html=False)

        fig_current = px.line(df, y="current", title="Current vs Time Step")
        graph_current = fig_current.to_html(full_html=False)

        fig_power = px.line(df, y="power", title="Power vs Time Step")
        graph_power = fig_power.to_html(full_html=False)

        if prediction == "Good":
            color = "green"
        elif prediction == "Moderate":
            color = "orange"
        else:
            color = "red"

        summary_html = f"""
        <div style="padding:20px; border-radius:10px; background-color:#f5f5f5; margin-bottom:20px;">
            <h2 style="color:{color};">Prediction Result</h2>
            <p><b>Battery Health Status:</b> {prediction}</p>
            <p><b>Battery Health Score:</b> {round(health_score, 2)}%</p>
            <p><b>Remaining Useful Life:</b> {predicted_rul} cycles</p>
        </div>
        """

        graphs_html = f"""
        <div style="display:flex; gap:20px;">
            <div style="width:50%">{graph_voltage}</div>
            <div style="width:50%">{graph_current}</div>
        </div>
        <div style="margin-top:20px;">
            {graph_power}
        </div>
        """
        
        table_html = df.to_html(index=False)

        return summary_html + graphs_html + "<h3>Uploaded Battery Data</h3>" + table_html
    return '''
    <h2>Upload Battery CSV</h2>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit">
    </form>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)