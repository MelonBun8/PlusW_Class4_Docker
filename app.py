from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
	return "Welcome to Saad's DevOps Docker Lab!"

@app.route("/about")
def about():
	return "My first Flask application on AWS EC2."

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)
