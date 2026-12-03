from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db
from models import Customer
from utils import login_required

customers_bp = Blueprint("customers", __name__, url_prefix="/customers")

@customers_bp.route("/")
@login_required
def index():
    q = request.args.get("q", "").strip()
    query = Customer.query
    if q:
        query = query.filter(Customer.name.contains(q) | Customer.phone.contains(q))
    return render_template("customers.html", customers=query.order_by(Customer.id.desc()).all())

@customers_bp.route("/add", methods=["GET", "POST"])
@customers_bp.route("/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def form(item_id=None):
    item = Customer.query.get_or_404(item_id) if item_id else Customer()
    if request.method == "POST":
        item.name = request.form.get("name", "").strip()
        item.phone = request.form.get("phone", "").strip() or None
        item.email = request.form.get("email", "").strip()
        item.address = request.form.get("address", "").strip()
        if not item.name:
            flash("Vui lòng nhập tên khách hàng.", "danger")
        else:
            db.session.add(item)
            try:
                db.session.commit()
                return redirect(url_for("customers.index"))
            except Exception:
                db.session.rollback()
                flash("Số điện thoại có thể đã được sử dụng.", "danger")
    return render_template("customer_form.html", item=item)

@customers_bp.route("/<int:item_id>/delete", methods=["POST"])
@login_required
def delete(item_id):
    item = Customer.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for("customers.index"))
