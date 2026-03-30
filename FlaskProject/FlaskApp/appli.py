from flask import Flask, render_template, request

app = Flask(__name__)
app.secret_key = "secret_key"


state = {
    "users": 120,
    "orders": 45,
    "revenue": "₹25,000",
    "status": "Running"
}

activities = [
    {"time": "10:00 AM", "user": "Alice", "action": "Login"},
    {"time": "10:30 AM", "user": "Bob", "action": "Added Data"},
    {"time": "11:00 AM", "user": "Charlie", "action": "Deleted Record"},
    {"time": "11:30 AM", "user": "David", "action": "Updated Profile"}
]


@app.route("/")
def home():
    search = request.args.get("search", "").strip()

    if search:
        filtered = [
            act for act in activities
            if search.lower() in act["user"].lower()
        ]
    else:
        filtered = activities

    return render_template(
        "dashboard.html",
        state=state,
        activities=filtered
    )


if __name__ == "__main__":
    app.run(debug=True)