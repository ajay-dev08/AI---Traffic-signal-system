from flask import Flask

app = Flask(__name__)

vehicle_count = {
    "North": 20,
    "South": 15,
    "East": 25,
    "West": 10
}

highest = max(vehicle_count, key=vehicle_count.get)
green_time = 45

@app.route("/")
def home():

    html = f"""
    <h1>🚦 AI Traffic Dashboard</h1>

    <h2>North : {vehicle_count['North']}</h2>
    <h2>South : {vehicle_count['South']}</h2>
    <h2>East : {vehicle_count['East']}</h2>
    <h2>West : {vehicle_count['West']}</h2>

    <hr>

    <h2>🟢 Green Signal : {highest}</h2>
    <h2>⏱ Green Time : {green_time} Seconds</h2>
    """

    return html

if __name__ == "__main__":
    app.run(debug=True)