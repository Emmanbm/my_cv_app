from flask import Blueprint, redirect, render_template, request, url_for
import os
from app.models.Application import Application
from app.models.User import User
from werkzeug.utils import secure_filename
from app.extensions import db

UPLOAD_FOLDER = os.path.join(os.getcwd(), "app", "static", "uploads", "users")

user_bp = Blueprint("user", __name__)

@user_bp.route("/user/<int:user_id>")
def user_detail(user_id: int):
    user = User.query.get_or_404(user_id)
    # applications = Application.query.filter_by(user_id=user_id).order_by(Application.created_at.desc()).all()
    return render_template("user_detail.html", user=user)

@user_bp.route("/user/new", methods=["GET", "POST"])
def new_user():
    if request.method == "POST":
        firstname = request.form.get("firstname", "").strip().title()
        lastname = request.form.get("lastname", "").strip().upper()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        address = request.form.get("address", "").strip()

        errors = []

        if not firstname:
            errors.append("Le prénom est réquis")
        if not lastname:
            errors.append("Le nom est réquis")
        if not email:
            errors.append("L'email est réquis")
        if errors:
            return render_template("user_form.html", errors=errors)

        skills = {'hardskills': [], 'softskills': [], 'languages': [], 'interests': []}
        for k in skills.keys():
            skills[k] = [s.strip() for s in request.form.get(k, "").split(",") if s.strip()]

        link_titles = request.form.getlist("link_title")
        link_urls = request.form.getlist("link_url")
        links = {}
        for t, u in zip(link_titles, link_urls):
            title = t.strip()
            url = u.strip()
            if title and url:
                links[title] = url

        user = User(firstname=firstname, lastname=lastname, email=email, phone=phone, address=address, links=links, **skills)

        image = request.files.get("image")
        print(image)
        if image and image.filename:
            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            filename = secure_filename(image.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            image.save(filepath)
            user.image = os.path.join("uploads", "users", filename)

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("main.home"))

    return render_template("user_form.html")
