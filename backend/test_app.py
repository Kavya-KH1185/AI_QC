from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "✅ Flask is running!"

@app.route("/testdb")
def testdb():
    return "✅ Test route is working!"

if __name__ == "__main__":
    app.run(debug=True)
