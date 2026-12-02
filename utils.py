
from functools import wraps
from flask import session, redirect, url_for, flash


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Vui lòng đăng nhập để tiếp tục!", "error")
            return redirect(url_for("auth.login"))

        return view(*args, **kwargs)

    return wrapped


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Vui lòng đăng nhập để tiếp tục!", "error")
            return redirect(url_for("auth.login"))

        if session.get("role") != "admin":
            flash("Bạn không có quyền truy cập chức năng này!", "error")
            return redirect(url_for("index"))

        return view(*args, **kwargs)

    return wrapped
