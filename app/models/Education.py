from app.extensions import db

class Education(db.Model):
    __tablename__ = "educations"

    id = db.Column(db.Integer, primary_key=True)
    school = db.Column(db.String(120), nullable=False)
    location = db.Column(db.String(120))
    degree = db.Column(db.String(120))
    level = db.Column(db.String(120))
    dates = db.Column(db.String(120))
    logo = db.Column(db.String(255))  # URL du logo

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("User", back_populates="education")

    def to_json(self):
        return {
            "id": self.id,
            "Etablissement": self.school,
            "Lieu": self.location,
            "Diplôme": self.degree,
            "Niveau d'étude": self.level,
            "Dates": self.dates,
            "Logo": self.logo,
        }