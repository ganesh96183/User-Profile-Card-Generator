
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    # Receive data from frontend
    name = request.form.get("name")
    bio = request.form.get("bio")
    image = request.form.get("image")

    # Process the data
    profile = {
        "name": name,
        "bio": bio,
        "image": image
    }

    # Return formatted profile card
    return render_template("index.html", profile=profile)


if __name__ == "__main__":
    app.run(debug=True)
