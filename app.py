from flask import Flask
from flask_cors import CORS
from routes.product_routes import product_routes

app = Flask(__name__)
CORS(app)

app.register_blueprint(product_routes)

@app.route("/")
def home():
    return {"message":"Cloud E-commerce API running 🚀"}

@app.route("/health")
def health():
    return {"status":"ok"}

if __name__ == "__main__":
    app.run(debug=True)