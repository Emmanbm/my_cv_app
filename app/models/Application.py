from app.extensions import db
from sqlalchemy.dialects.sqlite import JSON
from datetime import datetime

class Application(db.Model):
    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("User", back_populates="applications")

    job_title = db.Column(db.String(150), nullable=False)
    company = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    keywords = db.Column(JSON, default=list)
    url = db.Column(db.String(300))

    cv_json = db.Column(JSON)
    letter_json = db.Column(JSON)

    status = db.Column(db.String(50), default="À générer")
    application_date  = db.Column(db.DateTime)
    response_date  = db.Column(db.DateTime)
    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)