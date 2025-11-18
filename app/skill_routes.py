from flask import render_template, request
from app import db
from app.models import User
from app.utils.config_extra import LANGUAGE_LEVELS
from sqlalchemy.orm.attributes import flag_modified


def get_skills(user_id: int):
    user = User.query.get_or_404(user_id)
    return render_template("user_skills.html", user=user)

def add_skill(user_id: int, type_: str):
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    skill = data.get("skill", "").strip().lower()
    if type_ == "hard":
        hardskills = set(user.hardskills)
        if skill:
            hardskills.add(skill)
        user.hardskills = sorted(hardskills)
        flag_modified(user, "hardskills")
    elif type_ == "soft":
        softskills = set(user.softskills)
        if skill:
            softskills.add(skill)
        user.softskills = sorted(softskills)
        flag_modified(user, "softskills")

    db.session.commit()

    return {"success": True}

def delete_skill(user_id: int, type_: str):
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    skill = data.get("skill", "").strip().lower()
    if type_ == "hard":
        hardskills = user.hardskills
        user.hardskills = [s for s in hardskills if s != skill]
        flag_modified(user, "hardskills")
    elif type_ == "soft":
        softskills = user.softskills
        user.softskills = [s for s in softskills if s != skill]
        flag_modified(user, "softskills")

    db.session.commit()
    return {"success": True}

def get_languages(user_id: int):
    user = User.query.get_or_404(user_id)
    return render_template("user_languages.html", user=user, language_levels=LANGUAGE_LEVELS)

def add_language(user_id: int):
    user = User.query.get_or_404(user_id)
    data = request.get_json()

    name = data.get("name").strip()
    level = data.get("level")

    if not name or not level:
        return {"error": "Missing fields"}, 400
    for lang in user.languages:
        if lang["name"].lower() == name.lower():
            return {"error": "Language already exists"}, 400

    flag_modified(user, "languages")
    user.languages.append(dict(name=name, level=level))
    db.session.commit()

    return {"success": True}

def delete_language(user_id: int):
    user = User.query.get_or_404(user_id)
    data = request.get_json()

    name = data.get("name").strip()

    user.languages = [l for l in user.languages if l["name"] != name]

    flag_modified(user, "languages")
    db.session.commit()

    return {"success": True}