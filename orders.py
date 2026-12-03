from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db
from models import Order, OrderItem, Product, Customer, Employee
from utils import login_required

orders_bp = Blueprint("orders", __name__, url_prefix="/orders")

@orders_bp.route("/")
@login_required
def index():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template("orders.html", orders=orders)

@orders_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    products = Product.query.filter_by(active=True).order_by(Product.name).all()
    customers = Customer.query.order_by(Customer.name).all()
    employees = Employee.query.filter_by(active=True).order_by(Employee.name).all()
    if request.method == "POST":
        product_ids = request.form.getlist("product_id")
        items = []
        total = 0
        for pid in product_ids:
            try:
                product = Product.query.get(int(pid))
                quantity = int(request.form.get(f"quantity_{pid}", "0"))
            except (ValueError, TypeError):
                product, quantity = None, 0
            if product and product.active and quantity > 0:
                items.append((product, quantity))
                total += product.price * quantity
        if not items:
            flash("Đơn hàng cần ít nhất một sản phẩm có số lượng hợp lệ.", "danger")
        else:
            customer_id = request.form.get("customer_id") or None
            employee_id = request.form.get("employee_id") or None
            order = Order(customer_id=int(customer_id) if customer_id else None,
                          employee_id=int(employee_id) if employee_id else None,
                          total=total, status="Hoàn thành")
            db.session.add(order)
            db.session.flush()
            for product, quantity in items:
                db.session.add(OrderItem(order_id=order.id, product_id=product.id,
                                         quantity=quantity, unit_price=product.price))
            db.session.commit()
            flash("Tạo đơn hàng thành công.", "success")
            return redirect(url_for("orders.index"))
    return render_template("order_create.html", products=products, customers=customers, employees=employees)

@orders_bp.route("/<int:order_id>")
@login_required
def detail(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template("order_detail.html", order=order)
