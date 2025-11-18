from flask import render_template, request, redirect, url_for, current_app as app
from app import db
from app.entity_routes import entity_delete, entity_edit, entity_list, entity_new
from app.models import User
from app.skill_routes import add_language, add_skill, delete_language, delete_skill, get_languages, get_skills
from app.utils.config_extra import EXTRAS_LINKS
from app.utils.utils import allowed_file
from werkzeug.utils import secure_filename
import os

def home():
    users = User.query.all()
    return render_template("home.html", users=users)

def user_new():
    if request.method == "POST":
        firstname = request.form["firstname"].strip()
        lastname = request.form["lastname"].strip()
        email = request.form["email"].strip()

        user = User(firstname=firstname, lastname=lastname, email=email)

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("home"))

    return render_template("user_new.html")

def user_detail(user_id: int):
    user = User.query.get_or_404(user_id)
    initials = f"{user.firstname[0]}{user.lastname[0]}"
    return render_template("user_detail.html", user=user, initials=initials)

def user_edit(user_id: int):
    user = User.query.get_or_404(user_id)

    if request.method == "POST":
        user.firstname = request.form["firstname"].strip()
        user.lastname = request.form["lastname"].strip()
        user.city = request.form["city"].strip()
        user.phone = request.form["phone"].strip()

        new_email = request.form["email"].strip()
        if new_email != user.email:
            existing = User.query.filter_by(email=new_email).first()
            if existing:
                return render_template("user_edit.html", user=user, error="Cet email est déjà utilisé.")

        user.email = new_email

        db.session.commit()

        return redirect(url_for("user_detail", user_id=user.id))
    return render_template("user_edit.html", user=user)

def user_upload_photo(user_id: int):
    user = User.query.get_or_404(user_id)

    if request.method == "POST":
        print(request.files)
        if "photo" not in request.files:
            return render_template("user_upload_photo.html", user=user, error="Aucun fichier reçu.")

        file = request.files["photo"]

        if file.filename == "":
            return render_template("user_upload_photo.html", user=user, error="Aucun fichier sélectionné.")

        if not allowed_file(file.filename):
            return render_template("user_upload_photo.html", user=user, error="Format non autorisé. Formats supportés: png, jpg, jpeg, gif.")

        filename = secure_filename(file.filename)

        filename = f"user_{user.id}_{filename}"

        path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(path)

        user.profile_image = f"static/uploads/{filename}"
        db.session.commit()

        return redirect(url_for("user_detail", user_id=user.id))

    return render_template("user_upload_photo.html", user=user)

def user_extra(user_id: int):
    user = User.query.get_or_404(user_id)
    if request.method == "POST":
        user.links = {k: v for k, v in request.form.items() if k in EXTRAS_LINKS}
        db.session.commit()
        return redirect(url_for("user_detail", user_id=user.id))
    return render_template("user_extra.html", user=user, extra_links=EXTRAS_LINKS)

app.add_url_rule("/", "home", home)

app.add_url_rule("/users/new", "user_new", user_new, methods=["GET", "POST"])
app.add_url_rule("/users/<int:user_id>", "user_detail", user_detail, methods=["GET", "POST"])
app.add_url_rule("/users/<int:user_id>/edit", "user_edit", user_edit, methods=["GET", "POST"])
app.add_url_rule("/users/<int:user_id>/upload-photo", "user_upload_photo", user_upload_photo, methods=["GET", "POST"])

app.add_url_rule("/users/<int:user_id>/extra", "user_extra", user_extra, methods=["GET", "POST"])

app.add_url_rule("/users/<int:user_id>/languages/get", "get_languages", get_languages)
app.add_url_rule("/users/<int:user_id>/languages/add", "add_language", add_language, methods=["POST"])
app.add_url_rule("/users/<int:user_id>/languages/delete", "delete_language", delete_language, methods=["DELETE"])

app.add_url_rule("/users/<int:user_id>/skills/get", "get_skills", get_skills)
app.add_url_rule("/users/<int:user_id>/<string:type_>/skills/add", "add_skill", add_skill, methods=["POST"])
app.add_url_rule("/users/<int:user_id>/<string:type_>/skills/delete", "delete_skill", delete_skill, methods=["DELETE"])

app.add_url_rule("/users/<int:user_id>/<string:entity>", "entity_list", entity_list)
app.add_url_rule("/users/<int:user_id>/<string:entity>/new", "entity_new", entity_new, methods=["GET", "POST"])
app.add_url_rule("/users/<int:user_id>/<string:entity>/<int:item_id>/edit", "entity_edit", entity_edit, methods=["GET", "POST"])
app.add_url_rule("/users/<int:user_id>/<string:entity>/<int:item_id>/delete", "entity_delete", entity_delete)
