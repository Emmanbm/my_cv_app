from flask import Blueprint, request, render_template, redirect, url_for
from app.extensions import db
from app.models.Application import Application

application_bp = Blueprint("application", __name__)

@application_bp.route("/user/<int:user_id>/new", methods=["GET", "POST"])
def new_application(user_id: int):
    if request.method == "POST":
        app_entry = Application(
            user_id=user_id,
            job_title=request.form.get("title"),
            company=request.form.get("company"),
            description=request.form.get("description"),
            url=request.form.get("url"),
            keywords=request.form.getlist("keywords"),
        )
        db.session.add(app_entry)
        db.session.commit()

        return redirect(url_for("user.user_detail", user_id=user_id))

    return render_template("application_form.html", user_id=user_id)
