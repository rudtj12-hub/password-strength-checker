import re

from flask import Flask, render_template, request

app = Flask(__name__)


def check_password(password):
    errors = []

    if len(password) < 12:
        errors.append("Password must be at least 12 characters long.")

    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain at least one uppercase letter.")

    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least one lowercase letter.")

    if not re.search(r"[0-9]", password):
        errors.append("Password must contain at least one number.")

    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        errors.append("Password must contain at least one special symbol.")

    return errors


@app.route("/", methods=["GET", "POST"])
def home():
    errors = []
    success = False

    if request.method == "POST":
        password = request.form.get("password", "")
        errors = check_password(password)

        if not errors:
            success = True

    return render_template(
        "index.html",
        errors=errors,
        success=success
    )


if __name__ == "__main__":
    app.run(debug=True)