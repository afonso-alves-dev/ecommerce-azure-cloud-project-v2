from flask import Blueprint,request,jsonify
from services.product_service import get_products,add_product

product_routes = Blueprint("products",__name__)

@product_routes.route("/products",methods=["GET"])
def list_products():
    return jsonify(get_products())

@product_routes.route("/products",methods=["POST"])
def create_product():
    data = request.json

    if not data.get("name") or not data.get("price"):
        return {"error":"name and price required"},400

    product = add_product(data)

    return jsonify(product),201