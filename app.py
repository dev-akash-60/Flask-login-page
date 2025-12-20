from flask import Flask, request, url_for, session, redirect, Response
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

app = Flask(__name__)

# Secret key (safe fallback for GitHub)
app.secret_key = os.getenv("SECRET_KEY", "dev-key-for-github-demo")

# Credentials from .env (with demo defaults)
APP_USERNAME = os.getenv("APP_USERNAME", "demo_user")
APP_PASSWORD = os.getenv("APP_PASSWORD", "demo_pass")


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == APP_USERNAME and password == APP_PASSWORD:
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            return Response(
                "Invalid credentials. Try again!",
                mimetype="text/plain"
            )

    return """
        <h1>Credit Card Fraud Detection</h1>
        <h2>Login Page</h2>
        <form method="POST">
            Username: <input type="text" name="username" required><br><br>
            Password: <input type="password" name="password" required><br><br>
            <input type="submit" value="Login">
        </form>
    """


@app.route("/welcome")
def welcome():
    if "user" in session:
        return f"""
            <h2>Welcome, {session['user']}!</h2>
            <a href="{url_for('logout')}">Logout</a>
        """
    return redirect(url_for("login"))


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
