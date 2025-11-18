from app.models import Education, Experience, Project


ENTITIES = {
    "experiences": {
        "label": "Expériences professionnelles",
        "model": Experience,
        "fields": {
            "company": "Nom de l'entreprise",
            "location": "Ville",
            "role": "Rôle",
            "start_date": "Date de début",
            "end_date": "Date de fin",
            "missions": "Missions",
            "logo": "Logo de l'entreprise"
        },
        "display_fields": ["role", "company", "dates"]
    },
    "projects": {
        "label": "Projets professionnels",
        "model": Project,
        "fields": {
            "title": "Titre du projet",
            "start_date": "Date de début",
            "end_date": "Date de fin",
            "missions": "Missions"
        },
        "display_fields": ["title", "dates"]
    },
    "education": {
        "label": "Éducation",
        "model": Education,
        "fields": {
            "school": "Établissement",
            "location": "Ville",
            "degree": "Diplôme",
            "start_date": "Date de début",
            "end_date": "Date de fin",
            "logo": "Logo de l'établissement"
        },
        "display_fields": ["degree", "school", "dates"]
    }
}
