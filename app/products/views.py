from flask import render_template
from . import products_bp

@products_bp.route("/")
def show_products():
    items = ["Молоко", "Хліб", "Яблука"]
    return render_template("products/list.html", items=items)
