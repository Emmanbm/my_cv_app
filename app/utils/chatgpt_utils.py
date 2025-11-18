from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_cv_json(user_infos: dict, job_infos: dict):
    pass

def generate_letter_json(user_infos: dict, job_infos: dict):
    pass

def humanize_text(text: str, tone="formel"):
    prompt = f"Réécris ce texte dans un ton {tone}, humain, fluide et naturel: \n\n{text}"
    resp = client.chat.completions.create(
        model="gpt-5", 
        messages=[
            {"role": "system", "content": "Tu es un redacteur professionnel."},
            {"role": "user", "content": prompt},
        ]
    )
    return resp.choices[0].message.content
