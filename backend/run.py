# run.py
from flask import Flask
from flask_cors import CORS
from routes.cricket_routes import cricket_bp

app = Flask(__name__)
CORS(app)

# register blueprint
app.register_blueprint(cricket_bp, url_prefix="/api")

@app.route("/")
def home():
    return {"message": "Cricket Simulator Backend is running!"}

if __name__ == "__main__":
    # make sure to run this file from the backend folder
    app.run(host="127.0.0.1", port=5000, debug=True)
