import json
import unicodedata
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
if not DATA_DIR.exists():
    DATA_DIR = BASE_DIR

open_quizz_db_data = [
    ("Animaux", "Musée d'Orsay", str(DATA_DIR / "animaux_leschats_confirme.json")),
    ("Animaux", "Musée du Louvre", str(DATA_DIR / "animaux_leschats_debutant.json")),
    ("Animaux", "Centre Pompidou", str(DATA_DIR / "animaux_leschats_expert.json")),
    ("Arts", "Musee du Louvre", str(DATA_DIR / "arts_museedulouvre_debutant.json")),
    ("Arts", "Musee du Louvre", str(DATA_DIR / "arts_museedulouvre_expert.json")),
    ("Arts", "Musee du Louvre", str(DATA_DIR / "arts_museedulouvre_confirme.json")),
]


def strip_accents(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def get_quizz_filename(categorie, titre, difficulte):
    return (
        strip_accents(categorie)
        .lower()
        .replace(" ", "")
        + "_"
        + strip_accents(titre).lower().replace(" ", "")
        + "_"
        + strip_accents(difficulte).lower().replace(" ", "")
        + ".json"
    )


def print_summary(categorie, titre, difficulte, questions):
    print(f"Titre du questionnaire: {titre}")
    print(f"Catégorie: {categorie}")
    print(f"Difficulté: {difficulte}")
    print(f"Nombre total de questions: {len(questions)}")
    for index, question in enumerate(questions, start=1):
        question_title = question.get("titre") or question.get("question") or "<sans titre>"
        print(f"Question n°{index}/{len(questions)}: {question_title}")
    print("end\n")


def generate_json_file(categorie, titre, url):
    out_questionnaire_data = {"categorie": categorie, "titre": titre, "questions": []}
    data = {}

    path = Path(url)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if "quizz" in data and isinstance(data["quizz"], dict):
        all_quizz = data.get("quizz", {}).get("fr", {})
        for quizz_title, quizz_data in all_quizz.items():
            out_filename = get_quizz_filename(categorie, titre, quizz_title)
            print(f"Questionnaire file: {out_filename}")
            print_summary(categorie, titre, quizz_title, quizz_data)

            out_questionnaire_data["difficulte"] = quizz_title
            out_questionnaire_data["questions"] = []
            for question in quizz_data:
                question_dict = {
                    "titre": question.get("question", ""),
                    "choix": [],
                }
                for ch in question.get("propositions", []):
                    question_dict["choix"].append((ch, ch == question.get("réponse")))
                out_questionnaire_data["questions"].append(question_dict)

            out_json = json.dumps(out_questionnaire_data, ensure_ascii=False, indent=2)
            with open(out_filename, "w", encoding="utf-8") as file:
                file.write(out_json)

    elif "questions" in data and isinstance(data["questions"], list):
        difficulte = data.get("difficulte", "unknown")
        out_filename = get_quizz_filename(categorie, titre, difficulte)
        print(f"Existing quiz file: {url}")
        print(f"Questionnaire file: {out_filename}")
        print_summary(categorie, titre, difficulte, data["questions"])
    else:
        print(f"No quiz data found in {url}")


def main():
    if len(sys.argv) > 1:
        input_path = Path(sys.argv[1])
        if not input_path.exists():
            raise FileNotFoundError(f"File not found: {input_path}")
        with input_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        categorie = data.get("categorie", "unknown")
        titre = data.get("titre", input_path.stem)
        generate_json_file(categorie, titre, str(input_path))
    else:
        for quizz_data in open_quizz_db_data:
            generate_json_file(quizz_data[0], quizz_data[1], quizz_data[2])


if __name__ == "__main__":
    main()
