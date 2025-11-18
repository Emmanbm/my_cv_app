from app import db
from sqlalchemy.dialects.sqlite import JSON

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(80), nullable=False)
    lastname = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(200), nullable=False, unique=True)

    profile_image = db.Column(db.String(255))

    phone = db.Column(db.String(50))
    city = db.Column(db.String(150))

    links = db.Column(JSON, default=dict)

    languages = db.Column(JSON, default=list)
    hardskills = db.Column(JSON, default=list)
    softskills = db.Column(JSON, default=list)

    experiences = db.relationship("Experience", backref="user", cascade="all, delete-orphan")
    experiences = db.relationship("Project", backref="user", cascade="all, delete-orphan")
    experiences = db.relationship("Education", backref="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User {self.firstname} {self.lastname} - {self.email}>"

class Experience(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(150))
    missions = db.Column(db.Text)
    logo = db.Column(db.String(1024))

    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    @property
    def dates(self):
        if not self.start_date:
            return None
        start_str = self.start_date.strftime("%m/%Y")
        if self.end_date:
            end_str = self.end_date.strftime("%m/%Y")
        else:
            end_str = "Présent"
        return f"{start_str} - {end_str}"

    def __repr__(self):
        return f"<Experience {self.role} @ {self.company}>"

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    # dates = db.Column(db.String(120))
    missions = db.Column(db.Text)

    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    @property
    def dates(self):
        if not self.start_date:
            return None
        start_str = self.start_date.strftime("%m/%Y")
        if self.end_date:
            end_str = self.end_date.strftime("%m/%Y")
        else:
            end_str = "Présent"
        return f"{start_str} - {end_str}"

    def __repr__(self):
        return f"<Project {self.title}>"

class Education(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    school = db.Column(db.String(120), nullable=False)
    location = db.Column(db.String(120))
    degree = db.Column(db.String(120))
    logo = db.Column(db.String(255))  # URL du logo

    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    @property
    def dates(self):
        if not self.start_date:
            return None
        start_str = self.start_date.strftime("%m/%Y")
        if self.end_date:
            end_str = self.end_date.strftime("%m/%Y")
        else:
            end_str = "Présent"
        return f"{start_str} - {end_str}"

    def __repr__(self):
        return f"<Education {self.degree} @ {self.school}>"