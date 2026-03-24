from functools import wraps
from flask import session, redirect, request
from .db import get_conn

def current_user():
    if session.get("username"):
        return {
            "username": session["username"],
            "role": session.get("role", "analyst"),
        }

    trusted_header = request.headers.get("X-Forwarded-User")
    if trusted_header:
        conn = get_conn()
        row = conn.execute(
            "SELECT username, role FROM users WHERE username = ?",
            (trusted_header,),
        ).fetchone()
        conn.close()
        if row:
            return {"username": row["username"], "role": row["role"]}
    return None

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not current_user():
            return redirect("/login")
        return fn(*args, **kwargs)
    return wrapper

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = current_user()
        if not user or user.get("role") != "admin":
            return {"error": "forbidden"}, 403
        return fn(*args, **kwargs)
    return wrapper
