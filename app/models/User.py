from app.extensions import db
from sqlalchemy.dialects.sqlite import JSON
from datetime import datetime

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    firstname = db.Column(db.String(150))
    lastname = db.Column(db.String(150))
    email = db.Column(db.String(300), unique=True)
    image = db.Column(db.String(150))

    phone = db.Column(db.String(20))
    address = db.Column(db.String(150))

    links = db.Column(JSON, default=dict)

    hardskills = db.Column(JSON, default=list)
    softskills = db.Column(JSON, default=list)
    languages = db.Column(JSON, default=list)

    # experience = db.Column(JSON, default=list)
    # projects = db.Column(JSON, default=list)
    # education = db.Column(JSON, default=list)

    interests = db.Column(JSON, default=list)

    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    experience = db.relationship("Experience", back_populates="user", cascade="all, delete-orphan")
    projects = db.relationship("Project", back_populates="user", cascade="all, delete-orphan")
    education = db.relationship("Education", back_populates="user", cascade="all, delete-orphan")

    applications = db.relationship("Application", back_populates="user", cascade="all, delete-orphan")
