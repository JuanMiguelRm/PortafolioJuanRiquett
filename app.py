import os
from flask import Flask, render_template, send_from_directory
import data

app = Flask(__name__)


@app.route("/")
def index():
    return render_template(
        "index.html", p=data.PROFILE, about=data.ABOUT, stack=data.STACK,
        experience=data.EXPERIENCE, projects=data.PROJECTS, skills=data.SKILLS,
        education=data.EDUCATION, certs=data.CERTS, languages=data.LANGUAGES,
    )


@app.route("/cv")
def cv():
    """Descarga directa del CV en PDF."""
    return send_from_directory(
        os.path.join(app.static_folder, "files"), data.PROFILE["cv_file"],
        as_attachment=True, download_name="CV_Juan_Riquett.pdf",
    )


@app.after_request
def security_headers(resp):
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["X-Frame-Options"] = "DENY"
    resp.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    resp.headers["Content-Security-Policy"] = (
        "default-src 'self'; style-src 'self' https://fonts.googleapis.com; "
        "style-src-attr 'unsafe-inline'; font-src https://fonts.gstatic.com; "
        "img-src 'self' data:; script-src 'self'; frame-ancestors 'none'"
    )
    return resp


if __name__ == "__main__":
    # Solo para uso local. En producción se usa: gunicorn app:app
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get("FLASK_DEBUG") == "1",  # debug apagado por defecto
    )
