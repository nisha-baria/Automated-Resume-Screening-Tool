import re

def deep_analyze(text):
    """
    To calculate skills, traits and score from Resume text.
    """
    # Technical Skill Mapping
    SKILL_REPO = {
        "Python": r"python|py",
        "Machine Learning": r"machine learning|ml|scikit|sklearn",
        "SQL": r"sql|postgresql|mysql|database",
        "Data Analysis": r"data analysis|pandas|numpy|matplotlib",
        "NLP": r"nlp|natural language processing|spacy|nltk"
    }
    
    found_skills = []
    for skill, pattern in SKILL_REPO.items():
        if re.search(pattern, text.lower()):
            found_skills.append(skill)
            
    # DNA Trait Mapping (Soft Skills)
    TRAIT_REPO = {
        "Leadership": r"managed|led|team|lead|coordinated",
        "Problem Solving": r"solved|optimized|debugged|solution|critical",
        "Experience": r"years|experience|senior|intern|specialist"
    }
    
    found_traits = [k for k, v in TRAIT_REPO.items() if re.search(v, text.lower())]
    
    # Advanced Weighted Scoring Logic
    # Technical skills weight 15 each, traits weight 10 each
    raw_score = (len(found_skills) * 15) + (len(found_traits) * 10)
    final_score = min(100, raw_score)
    
    return final_score, found_skills, found_traits