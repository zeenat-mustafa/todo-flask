from flask import Flask
from routers.todos import todos_bp

app = Flask(__name__)

app.register_blueprint(todos_bp)

@app.route("/")
def read_root():
    return {"message": "Hello, Flask!"}

if __name__ == "__main__":
    app.run(debug=True)