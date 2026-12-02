
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import db, Customer, Product, Order, OrderDetail

main = Blueprint("main", __name__)


@main.route("/orders")
def orders():
    orders = Order.query.order_by(Order.created_at.desc()).all()

    return render_template(
        "orders.html",
        orders=orders
    )


@main.route("/orders/add", methods=["GET", "POST"])
def add_order():

    customers = Customer.query.all()
    products = Product.query.all()

    if request.method == "POST":

        customer_id = request.form.get("customer_id", type=int)
        product_id = request.form.get("product_id", type=int)
        quantity = request.form.get("quantity", type=int)

        if not customer_id or not product_id or not quantity or quantity < 1:
            flash("Thông tin đơn hàng không hợp lệ!", "error")
            return redirect(url_for("main.add_order"))

        customer = Customer.query.get_or_404(customer_id)
        product = Product.query.get_or_404(product_id)

        order = Order(
            customer_id=customer.id,
            total_price=product.price * quantity
        )

        db.session.add(order)
        db.session.flush()

        detail = OrderDetail(
            order_id=order.id,
            product_id=product.id,
            quantity=quantity,
            price=product.price
        )

        db.session.add(detail)
        db.session.commit()

        flash("Tạo đơn hàng thành công!", "success")
        return redirect(url_for("main.orders"))

    return render_template(
        "order_create.html",
        customers=customers,
        products=products
    )


@main.route("/orders/<int:order_id>")
def order_detail(order_id):

    order = Order.query.get_or_404(order_id)

    return render_template(
        "order_detail.html",
        order=order
    )


@main.route("/orders/edit/<int:order_id>", methods=["GET", "POST"])
def edit_order(order_id):

    order = Order.query.get_or_404(order_id)

    if request.method == "POST":

        status = request.form.get("status")

        if status not in [
            "Chờ xác nhận",
            "Đang chuẩn bị",
            "Hoàn thành",
            "Đã hủy"
        ]:
            flash("Trạng thái không hợp lệ!", "error")
            return redirect(url_for("main.orders"))

        order.status = status
        db.session.commit()

        flash("Cập nhật đơn hàng thành công!", "success")
        return redirect(url_for("main.order_detail", order_id=order.id))

    return render_template(
        "order_edit.html",
        order=order
    )


@main.route("/orders/delete/<int:order_id>", methods=["POST"])
def delete_order(order_id):

    order = Order.query.get_or_404(order_id)

    db.session.delete(order)
    db.session.commit()

    flash("Xóa đơn hàng thành công!", "success")

    return redirect(url_for("main.orders"))

