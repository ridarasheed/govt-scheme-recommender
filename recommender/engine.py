# recommender/engine.py

from functools import lru_cache
from schemes.models import Scheme

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    SKLEARN_AVAILABLE = True
except Exception:
    SKLEARN_AVAILABLE = False


def clean_text(value):
    if value is None:
        return ''
    text = str(value).strip()
    if text.lower() in ['nan', 'none', 'null']:
        return ''
    return text


def contains_any(text, keywords):
    text = clean_text(text).lower()
    return any(keyword in text for keyword in keywords)


def build_scheme_document(scheme):
    fields = [
        scheme.scheme_name,
        scheme.short_title,
        scheme.level,
        scheme.state,
        scheme.ministry,
        scheme.department,
        scheme.beneficiary_type,
        scheme.target_beneficiaries,
        scheme.benefit_type,
        scheme.categories,
        scheme.sub_categories,
        scheme.tags,
        scheme.brief_description,
        scheme.detailed_description,
        scheme.benefits,
        scheme.eligibility,
        scheme.exclusions,
        scheme.application_mode,
        scheme.application_process,
        scheme.documents_required,
        scheme.references,
    ]
    return ' '.join([clean_text(field).lower() for field in fields if clean_text(field)])


def build_user_profile_text(profile):
    words = []

    if profile.age:
        if profile.age < 18:
            words.extend(['child', 'children', 'school', 'student'])
        elif 18 <= profile.age <= 35:
            words.extend(['youth', 'young', 'employment', 'skill', 'education'])
        elif profile.age >= 60:
            words.extend(['senior citizen', 'elderly', 'old age', 'pension'])

    if profile.gender:
        gender = profile.gender.lower()
        if gender == 'female':
            words.extend(['female', 'woman', 'women', 'girl'])
        elif gender == 'male':
            words.extend(['male', 'man', 'men'])

    if profile.state:
        words.append(profile.state.lower())

    if profile.caste:
        caste = profile.caste.lower()
        words.append(caste)
        if caste == 'sc':
            words.extend(['scheduled caste', 'sc'])
        elif caste == 'st':
            words.extend(['scheduled tribe', 'st', 'tribal'])
        elif caste == 'obc':
            words.extend(['obc', 'backward class'])

    if profile.annual_income:
        income_map = {
            'Below 1 LPA': ['low income', 'poor', 'bpl', 'economically weaker'],
            '1-2.5 LPA': ['low income', 'economically weaker'],
            '2.5-5 LPA': ['middle income'],
            '5-10 LPA': ['middle income'],
            'Above 10 LPA': ['high income'],
        }
        words.extend(income_map.get(profile.annual_income, []))

    if profile.occupation:
        words.append(profile.occupation.lower())

        occupation_map = {
            'Student': ['student', 'scholarship', 'education', 'college', 'school'],
            'Farmer': ['farmer', 'agriculture', 'kisan', 'crop', 'irrigation'],
            'Self Employed': ['self employment', 'entrepreneur', 'business', 'loan', 'msme'],
            'Salaried': ['employment', 'worker'],
            'Business': ['business', 'msme', 'startup', 'entrepreneur'],
            'Unemployed': ['unemployment', 'skill development', 'livelihood', 'job'],
            'Retired': ['pension', 'senior citizen'],
        }
        words.extend(occupation_map.get(profile.occupation, []))

    if profile.residence_type:
        residence = profile.residence_type.lower()
        words.append(residence)
        if residence == 'rural':
            words.extend(['village', 'rural', 'panchayat'])
        elif residence == 'urban':
            words.extend(['urban', 'city'])
        elif residence == 'semi-urban':
            words.extend(['semi urban'])

    if profile.is_bpl:
        words.extend(['bpl', 'below poverty line', 'poor', 'low income'])

    if profile.is_differently_abled:
        words.extend(['disability', 'disabled', 'divyang', 'special needs'])

    if profile.is_minority:
        words.extend(['minority', 'muslim', 'christian', 'sikh', 'jain', 'buddhist'])

    if profile.is_student or profile.occupation == 'Student':
        words.extend(['student', 'scholarship', 'education'])

    if profile.is_farmer or profile.occupation == 'Farmer':
        words.extend(['farmer', 'kisan', 'agriculture'])

    if profile.is_senior_citizen or (profile.age and profile.age >= 60):
        words.extend(['senior citizen', 'old age', 'pension', 'elderly'])

    return ' '.join(words)


def calculate_rule_score(profile, scheme):
    score = 0
    reasons = []

    scheme_text = build_scheme_document(scheme)
    scheme_state = clean_text(scheme.state).lower()
    scheme_level = clean_text(scheme.level).lower()

    # State matching
    if profile.state:
        user_state = profile.state.lower()
        if scheme_state == user_state:
            score += 20
            reasons.append(f"Matches your state: {profile.state}")
        elif scheme_level == 'central':
            score += 5
            reasons.append("Central scheme available broadly")

    # Gender matching
    if profile.gender == 'Female' and contains_any(scheme_text, ['women', 'woman', 'female', 'girl', 'widow', 'mother', 'maternity']):
        score += 12
        reasons.append("Relevant for women beneficiaries")

    if profile.gender == 'Male' and contains_any(scheme_text, ['male', 'men', 'man']):
        score += 6
        reasons.append("Relevant for male beneficiaries")

    # Occupation matching
    occupation_keywords = {
        'Student': ['student', 'scholarship', 'education', 'college', 'school'],
        'Farmer': ['farmer', 'agriculture', 'kisan', 'crop', 'irrigation'],
        'Self Employed': ['self employment', 'business', 'loan', 'entrepreneur', 'msme'],
        'Salaried': ['worker', 'employment'],
        'Business': ['business', 'startup', 'msme', 'entrepreneur'],
        'Unemployed': ['skill', 'training', 'employment', 'livelihood', 'job'],
        'Retired': ['pension', 'senior citizen', 'elderly'],
    }

    if profile.occupation in occupation_keywords:
        if contains_any(scheme_text, occupation_keywords[profile.occupation]):
            score += 15
            reasons.append(f"Relevant to your occupation: {profile.occupation}")

    # Age matching
    if profile.age:
        if profile.age >= 60 and contains_any(scheme_text, ['senior citizen', 'old age', 'elderly', 'pension']):
            score += 15
            reasons.append("Suitable for senior citizens")
        elif profile.age < 18 and contains_any(scheme_text, ['child', 'children', 'student', 'school']):
            score += 10
            reasons.append("Relevant to younger beneficiaries")
        elif 18 <= profile.age <= 35 and contains_any(scheme_text, ['youth', 'young', 'student', 'skill', 'employment', 'startup']):
            score += 10
            reasons.append("Relevant for youth applicants")

    # Caste matching
    if profile.caste == 'SC' and contains_any(scheme_text, ['sc', 'scheduled caste']):
        score += 12
        reasons.append("Relevant to SC category")
    elif profile.caste == 'ST' and contains_any(scheme_text, ['st', 'scheduled tribe', 'tribal']):
        score += 12
        reasons.append("Relevant to ST category")
    elif profile.caste == 'OBC' and contains_any(scheme_text, ['obc', 'backward class']):
        score += 10
        reasons.append("Relevant to OBC category")

    # Income / BPL
    low_income = profile.annual_income in ['Below 1 LPA', '1-2.5 LPA']
    if (profile.is_bpl or low_income) and contains_any(scheme_text, ['bpl', 'poor', 'economically weaker', 'low income', 'ews']):
        score += 12
        reasons.append("Suitable for low-income / BPL applicants")

    # Disability
    if profile.is_differently_abled and contains_any(scheme_text, ['disability', 'disabled', 'divyang', 'special needs']):
        score += 15
        reasons.append("Relevant for differently abled applicants")

    # Minority
    if profile.is_minority and contains_any(scheme_text, ['minority', 'muslim', 'christian', 'sikh', 'jain', 'buddhist']):
        score += 10
        reasons.append("Relevant for minority communities")

    # Explicit flags
    if (profile.is_student or profile.occupation == 'Student') and contains_any(scheme_text, ['student', 'scholarship', 'education']):
        score += 12
        reasons.append("Useful for students")

    if (profile.is_farmer or profile.occupation == 'Farmer') and contains_any(scheme_text, ['farmer', 'kisan', 'agriculture']):
        score += 12
        reasons.append("Useful for farmers")

    # Remove duplicate reasons
    reasons = list(dict.fromkeys(reasons))
    return score, reasons[:5]


@lru_cache(maxsize=1)
def get_scheme_index():
    schemes = list(Scheme.objects.all())

    if not schemes:
        return [], None, None

    documents = [build_scheme_document(scheme) for scheme in schemes]

    if not SKLEARN_AVAILABLE:
        return schemes, None, None

    try:
        vectorizer = TfidfVectorizer(
            stop_words='english',
            max_features=7000,
            ngram_range=(1, 2)
        )
        matrix = vectorizer.fit_transform(documents)
        return schemes, vectorizer, matrix
    except Exception:
        return schemes, None, None


def get_recommendations(profile, top_n=12):
    schemes, vectorizer, matrix = get_scheme_index()

    if not schemes:
        return []

    user_text = build_user_profile_text(profile)
    if not user_text.strip():
        return []

    similarity_scores = [0] * len(schemes)

    if vectorizer is not None and matrix is not None:
        try:
            user_vector = vectorizer.transform([user_text])
            similarity_scores = cosine_similarity(user_vector, matrix).flatten()
        except Exception:
            similarity_scores = [0] * len(schemes)

    recommendations = []

    for scheme, similarity in zip(schemes, similarity_scores):
        rule_score, reasons = calculate_rule_score(profile, scheme)

        # Hybrid score: text similarity + rule matching
        final_score = (float(similarity) * 70) + rule_score

        if final_score >= 8 or reasons:
            recommendations.append({
                'scheme': scheme,
                'score': round(min(final_score, 100), 2),
                'reasons': reasons,
            })

    recommendations.sort(key=lambda item: item['score'], reverse=True)
    return recommendations[:top_n]