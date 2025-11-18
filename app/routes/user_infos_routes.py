from flask import Blueprint, redirect, render_template, request, url_for
from app.extensions import db
from app.models.Education import Education
from app.models.Experience import Experience
from app.models.Project import Project
from app.models.User import User

user_infos_bp = Blueprint("infos", __name__)

infos = {
    "experience": {
        "fields": [
            {'label': 'Entreprise', 'name': 'company', 'type': 'text'},
            {'label': 'Poste', 'name': 'role', 'type': 'text'},
            {'label': 'Ville', 'name': 'location', 'type': 'text'},
            {'label': 'Dates', 'name': 'dates', 'type': 'text'},
            {'label': 'Missions', 'name': 'missions', 'type': 'textarea'},
            {'label': 'Logo (URL)', 'name': 'logo', 'type': 'text'},
        ]
    },
    "projects": {
        "fields": [
            {'label': 'Titre du projet', 'name': 'title', 'type': 'text'},
            {'label': 'Dates', 'name': 'dates', 'type': 'text'},
            {'label': 'Missions', 'name': 'missions', 'type': 'textarea'},
        ]
    },
    "education": {
        "fields": [
            {'label': 'École ou université', 'name': 'school', 'type': 'text'},
            {'label': 'Ville', 'name': 'location', 'type': 'text'},
            {'label': 'Diplôme', 'name': 'degree', 'type': 'text'},
            {'label': 'Niveau atteint', 'name': 'level', 'type': 'text'},
            {'label': 'Dates', 'name': 'dates', 'type': 'text'},
            {'label': 'Logo (URL)', 'name': 'logo', 'type': 'text'},
        ]
    },
}

@user_infos_bp.route("/user/<int:user_id>/<string:info>")
def show_infos(user_id: int, info: str):
    user = User.query.get_or_404(user_id)
    if info not in infos.keys() or not user:
        return render_template("error_404.html")

    current_infos = [item.to_json() for item in getattr(user, info, [])]

    return render_template("infos.html", user=user, info=info, user_infos=current_infos)

@user_infos_bp.route("/user/<int:user_id>/<string:info>/new", methods=["GET", "POST"])
def add_infos(user_id: int, info: str):
    user = User.query.get_or_404(user_id)
    if info not in infos.keys() or not user:
        return render_template("error_404.html")

    fields = infos[info]["fields"]

    if request.method == "POST":
        missions = [m.strip() for m in request.form.get("missions", "").split("\n") if m.strip()]

        if info == "experience":
            new_item = Experience(
                company=request.form["company"],
                role=request.form["role"],
                location=request.form["location"],
                dates=request.form["dates"],
                missions=missions,
                logo=request.form.get("logo"),
                user_id=user.id,
            )
        elif info == "projects":
            new_item = Project(
                title=request.form["title"],
                dates=request.form["dates"],
                missions=missions,
                user_id=user.id,
            )
        elif info == "education":
            new_item = Education(
                school=request.form["school"],
                location=request.form["location"],
                degree=request.form["degree"],
                level=request.form["level"],
                dates=request.form["dates"],
                logo=request.form.get("logo"),
                user_id=user.id,
            )

        db.session.add(new_item)
        db.session.commit()

        return redirect(url_for("infos.show_infos", user_id=user.id, info=info))
    return render_template("infos_form.html", user=user, fields=fields)