
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from sqlalchemy import text
from extensions import db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Vui lòng nhập đầy đủ thông tin!", "error")
            return render_template("login.html")

        user = db.session.execute(
            text("""
                SELECT id, username, password_hash,
                       full_name, role, is_active
                FROM Users
                WHERE username = :username
            """),
            {"username": username}
        ).mappings().first()

        if user is None:
            flash("Tên đăng nhập hoặc mật khẩu không đúng!", "error")
            return render_template("login.html")

        if not user["is_active"]:
            flash("Tài khoản đã bị khóa!", "error")
            return render_template("login.html")

        if not check_password_hash(user["password_hash"], password):
            flash("Tên đăng nhập hoặc mật khẩu không đúng!", "error")
            return render_template("login.html")

        session.clear()
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        session["full_name"] = user["full_name"]
        session["role"] = user["role"]

        flash("Đăng nhập thành công!", "success")
        return redirect(url_for("index"))

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Bạn đã đăng xuất!", "success")
    return redirect(url_for("auth.login"))
