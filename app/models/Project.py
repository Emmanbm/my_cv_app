from app.extensions import db

class Project(db.Model):
    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    dates = db.Column(db.String(120))
    missions = db.Column(db.Text)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("User", back_populates="projects")

    def to_json(self):
        return {
            "id": self.id,
            "Lieu": self.location,
            "Titre": self.title,
            "Missions": self.missions,
        }
