from flask import Flask, request, render_template, session
import secrets

app = Flask(__name__)
app.secret_key = "dev-secret"

def generate_csrf_token():
    token = secrets.token_hex(16)
    session["csrf_token"] = token
    return token

@app.route("/")
def index():
    token = generate_csrf_token()
    return render_template("form.html", csrf_token=token)

@app.route("/submit", methods=["POST"])
def submit():
    form_token = request.form.get("csrf_token")
    session_token = session.get("csrf_token")
    
    if not form_token or form_token != session_token:
        return "CSRF check failed - invalid request."
    
    message = request.form.get("message")
    return f"Request accepted. Message received: {message}"

if __name__ == "__main__":
    app.run(debug=True)