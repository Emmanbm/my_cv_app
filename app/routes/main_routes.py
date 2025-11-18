from flask import Blueprint, render_template, request

from app.models.Application import Application
from app.models.User import User

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def home():
    users = User.query.order_by(User.firstname).all()
    applications = Application.query.order_by(Application.created_at.desc()).all()
    return render_template("home.html", users=users, applications=applications)
