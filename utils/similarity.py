from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(resumes, job_desc):
    documents = resumes + [job_desc]
    
    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform(documents)
    
    scores = cosine_similarity(vectors[-1], vectors[:-1])
    return scores[0]

# 🔥 Skill extraction
def extract_skills(text, skills_list):
    found = []
    for skill in skills_list:
        if skill.lower() in text.lower():
            found.append(skill)
    return found