from flask import Blueprint, render_template, request, redirect, session
from .auth import login_required, admin_required, current_user
from .db import get_conn
from .services.evidence import read_evidence_file
from .services.enrichment import enrich_indicator
from .services.reports import load_cached_report
from .utils.log_parser import parse_audit_log

bp = Blueprint("ir_ops", __name__)

@bp.route("/")
def index():
    if current_user():
        return redirect("/dashboard")
    return redirect("/login")

@bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        conn = get_conn()
        row = conn.execute(
            "SELECT username, role FROM users WHERE username = ? AND password = ?",
            (username, password),
        ).fetchone()
        conn.close()
        if row:
            session["username"] = row["username"]
            session["role"] = row["role"]
            return redirect("/dashboard")
        error = "Invalid username or password."
    return render_template("login.html", error=error)

@bp.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@bp.route("/dashboard")
@login_required
def dashboard():
    conn = get_conn()
    incidents = conn.execute(
        "SELECT id, title, severity, status, owner, source_ip, created_at FROM incidents ORDER BY created_at DESC"
    ).fetchall()
    conn.close()
    return render_template("dashboard.html", incidents=incidents, user=current_user())

@bp.route("/incident/<int:incident_id>")
@login_required
def incident_detail(incident_id):
    conn = get_conn()
    incident = conn.execute("SELECT * FROM incidents WHERE id = ?", (incident_id,)).fetchone()
    notes = conn.execute("SELECT * FROM notes WHERE incident_id = ? ORDER BY created_at DESC", (incident_id,)).fetchall()
    conn.close()
    return render_template("incident.html", incident=incident, notes=notes, user=current_user())

@bp.route("/search")
@login_required
def search():
    q = request.args.get("q", "")
    conn = get_conn()
    sql = f'''
        SELECT id, title, severity, status, owner, source_ip, created_at
        FROM incidents
        WHERE title LIKE '%{q}%'
           OR summary LIKE '%{q}%'
           OR owner LIKE '%{q}%'
        ORDER BY created_at DESC
    '''
    rows = conn.execute(sql).fetchall()
    conn.close()
    return render_template("dashboard.html", incidents=rows, user=current_user(), query=q)

@bp.route("/evidence/view")
@login_required
def evidence_view():
    name = request.args.get("name", "case_001.txt")
    content = read_evidence_file(name)
    return render_template("evidence.html", content=content, name=name, user=current_user())

@bp.route("/api/enrich")
@login_required
def api_enrich():
    value = request.args.get("value", "")
    source = request.args.get("source")
    data = enrich_indicator(value, source=source)
    return data

@bp.route("/reports")
@admin_required
def reports():
    report = load_cached_report()
    return render_template("reports.html", report=report, user=current_user())

@bp.route("/admin/export")
@admin_required
def admin_export():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM incidents").fetchall()
    conn.close()
    return {
        "incidents": [dict(r) for r in rows],
        "requested_by": current_user()["username"]
    }

@bp.route("/internal/threat-feed")
def internal_threat_feed():
    value = request.args.get("value", "")
    return {
        "indicator": value,
        "confidence": "medium",
        "tags": ["suspicious", "triage"],
        "source": "local-lab-feed"
    }

@bp.route("/api/audit")
@admin_required
def audit_api():
    rows = parse_audit_log("data/audit.log")
    actor = request.args.get("actor")
    if actor:
        rows = [r for r in rows if r["actor"] == actor]
    return {"entries": rows}
