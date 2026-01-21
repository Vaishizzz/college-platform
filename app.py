from flask import Flask, render_template, request, redirect, session, flash
from database import (
    init_db,
    add_user,
    authenticate_user,
    get_user_by_username,
    update_password,
    add_post,
    get_posts,
    add_admin_log,
    get_admin_logs
)

app = Flask(__name__)
app.secret_key = "college-portal-secret-key"

# -------------------------------
# INIT DATABASE
# -------------------------------
init_db()

# -------------------------------
# HOME / LOGIN
# -------------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = authenticate_user(username, password)

        if user:
            session["user"] = user

            # ADMIN LOG
            add_admin_log(
                user["username"],
                user["role"],
                user["department"],
                "LOGIN"
            )

            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# -------------------------------
# SIGNUP
# -------------------------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        role = request.form["role"]
        department = request.form["department"]

        success = add_user(username, password, role, department)

        if not success:
            return render_template("signup.html", error="Username already exists")

        flash("Account created successfully. Please login.")
        return redirect("/")

    return render_template("signup.html")


# -------------------------------
# DASHBOARD ROUTER
# -------------------------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    role = session["user"]["role"]

    if role == "student":
        return render_template("student/dashboard.html")

    if role == "faculty":
        return render_template("faculty/dashboard.html")

    if role == "alumni":
        return render_template("alumni/dashboard.html")

    if role == "admin":
        return render_template("admin/dashboard.html")

    return redirect("/logout")


# -------------------------------
# COMMUNITY
# -------------------------------
@app.route("/community", methods=["GET", "POST"])
def community():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        message = request.form["message"]
        add_post(
            session["user"]["username"],
            session["user"]["role"],
            message
        )

    posts = get_posts()
    return render_template("community.html", posts=posts)


# -------------------------------
# FORGOT PASSWORD
# -------------------------------
@app.route("/forgot", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        username = request.form["username"]
        new_password = request.form["password"]

        user = get_user_by_username(username)
        if not user:
            return render_template("forgot.html", error="User not found")

        update_password(username, new_password)
        flash("Password updated successfully")
        return redirect("/")

    return render_template("forgot.html")


# -------------------------------
# LOGOUT
# -------------------------------
@app.route("/logout")
def logout():
    if "user" in session:
        u = session["user"]
        add_admin_log(
            u["username"],
            u["role"],
            u["department"],
            "LOGOUT"
        )

    session.clear()
    return redirect("/")


# -------------------------------
# ADMIN: VIEW LOGS
# -------------------------------
@app.route("/admin/logs")
def admin_logs():
    if "user" not in session or session["user"]["role"] != "admin":
        return redirect("/")

    logs = get_admin_logs()
    return render_template("admin/logs.html", logs=logs)


# -------------------------------
# RUN
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
