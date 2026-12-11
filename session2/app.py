from flask import Flask, render_template, request
app = Flask(__name__)
messages = []


@app.route("/")
def home():
    return render_template("index.html", messages=messages)

@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name")
    message = request.form.get("message")
    return f"Got it! {name} says: {message}"
if __name__ == "__main__":
    app.run(debug=True, port=8000)
