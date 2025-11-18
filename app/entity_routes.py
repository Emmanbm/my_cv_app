from flask import abort, render_template, request, redirect, url_for, current_app as app
from app import db
from app.models import User
from app.utils.config_entities import ENTITIES
from datetime import datetime, date
from sqlalchemy import case

def entity_list(user_id: int, entity: str):
    if entity not in ENTITIES:
        abort(404)

    user = User.query.get_or_404(user_id)
    config = ENTITIES[entity]
    model = config["model"]
    items = model.query.filter_by(user_id=user_id).order_by(
        case((model.end_date == None, 0), else_=1),
        model.end_date.desc(), model.start_date.desc())
    return render_template("entity_list.html", user=user, entity=entity, config=config, items=items)

def entity_new(user_id: int, entity: str):
    if entity not in ENTITIES:
        abort(404)

    user = User.query.get_or_404(user_id)
    config = ENTITIES[entity]
    model = config["model"]
    fields = config["fields"]

    if request.method == "POST":
        data = {field: request.form.get(field) for field in fields if field not in ("start_date", "end_date")}

        start_date_str = request.form.get("start_date", "").strip()
        end_date_str = request.form.get("end_date", "").strip()
        start_date = None
        end_date = None

        if start_date_str:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()

        if end_date_str:
            end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()
            if end_date == date.today():
                end_date = None

        item = model(user_id=user_id, start_date=start_date, end_date=end_date, **data)
        db.session.add(item)
        db.session.commit()
        return redirect(url_for("entity_list", user_id=user.id, entity=entity))
    return render_template("entity_form.html", user=user, entity=entity, config=config, item=None)

def entity_edit(user_id: int, entity: str, item_id: int):
    if entity not in ENTITIES:
        abort(404)

    user = User.query.get_or_404(user_id)
    config = ENTITIES[entity]
    model = config["model"]
    fields = config["fields"]
    item = model.query.get_or_404(item_id)

    if request.method == "POST":
        for field in fields:
            setattr(item, field, request.form.get(field))
        db.session.commit()
        return redirect(url_for("entity_list", user_id=user.id, entity=entity))
    return render_template("entity_form.html", user=user, entity=entity, config=config, item=item)


def entity_delete(user_id: int, entity: str, item_id: int):
    if entity not in ENTITIES:
        abort(404)

    user = User.query.get_or_404(user_id)
    config = ENTITIES[entity]
    model = config["model"]
    item = model.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for("entity_list", user_id=user.id, entity=entity))
