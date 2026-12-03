from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db
from models import Employee
from utils import login_required

employees_bp = Blueprint("employees", __name__, url_prefix="/employees")

@employees_bp.route("/")
@login_required
def index():
    q = request.args.get("q", "").strip()
    query = Employee.query
    if q:
        query = query.filter(Employee.name.contains(q) | Employee.phone.contains(q))
    return render_template("employees.html", employees=query.order_by(Employee.id.desc()).all())

@employees_bp.route("/add", methods=["GET", "POST"])
@employees_bp.route("/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def form(item_id=None):
    item = Employee.query.get_or_404(item_id) if item_id else Employee()
    if request.method == "POST":
        item.name = request.form.get("name", "").strip()
        item.phone = request.form.get("phone", "").strip()
        item.position = request.form.get("position", "Nhân viên")
        try:
            item.salary = int(request.form.get("salary", "0"))
        except ValueError:
            item.salary = -1
        if not item.name or item.salary < 0:
            flash("Tên nhân viên và mức lương hợp lệ là bắt buộc.", "danger")
        else:
            db.session.add(item)
            db.session.commit()
            return redirect(url_for("employees.index"))
    return render_template("employee_form.html", item=item)

@employees_bp.route("/<int:item_id>/delete", methods=["POST"])
@login_required
def delete(item_id):
    item = Employee.query.get_or_404(item_id)
    item.active = False
    db.session.commit()
    return redirect(url_for("employees.index"))
