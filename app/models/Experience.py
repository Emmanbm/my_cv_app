from app.extensions import db
from sqlalchemy.dialects.sqlite import JSON

class Experience(db.Model):
    __tablename__ = "experiences"

    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(150))
    dates = db.Column(db.String(150))
    missions = db.Column(JSON, default=list)
    logo = db.Column(db.String(1024))

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("User", back_populates="experience")

    def to_json(self):
        return {
            "id": self.id,
            "Entreprise": self.company,
            "Lieu": self.location,
            "Poste": self.role,
            "Missions": self.missions,
            "Dates": self.dates,
            "Logo": self.logo,
        }
