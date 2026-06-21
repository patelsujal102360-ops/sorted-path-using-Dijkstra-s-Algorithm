# app.py
from flask import Flask, render_template, request
from dijkstra import get_routes_and_shortest

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    routes = []
    shortest = None
    cities_list = ["Neverland", "Skull Rock", "Mermaid Lagoon", "Lost Boys Hideout", "Jakes Ship"]

    if request.method == "POST":
        start = request.form.get("start")
        end = request.form.get("end")
        routes, shortest = get_routes_and_shortest(start, end)

    return render_template("index.html", cities=cities_list, routes=routes, shortest=shortest)

if __name__ == "__main__":
    app.run(debug=True)
