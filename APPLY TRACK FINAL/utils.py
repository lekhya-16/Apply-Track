import re
from collections import Counter

def clean_text(text):
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    return words

def match_resume_to_jd(resume_text, jd_text):
    if not resume_text or not jd_text:
        return 0.0, []
    
    resume_words = set(clean_text(resume_text))
    jd_words = clean_text(jd_text)
    
    if not jd_words:
        return 0.0, []
    
    jd_word_counts = Counter(jd_words)
    unique_jd_words = set(jd_word_counts.keys())
    
    matched_words = resume_words.intersection(unique_jd_words)
    
    match_score = (len(matched_words) / len(unique_jd_words)) * 100
    missing_words = list(unique_jd_words - resume_words)
    
    return round(match_score, 2), missing_words[:10]