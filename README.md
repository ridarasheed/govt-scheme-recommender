# 🏛️ Government Scheme Recommendation System

[![Live Demo](https://img.shields.io/badge/Demo-Live_Website-2d6a4f?style=for-the-badge&logo=render&logoColor=white)](https://govt-scheme-recommender.onrender.com)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django 6](https://img.shields.io/badge/Django-6.0-092e20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)

> 🌐 **Live Application:** [https://govt-scheme-recommender.onrender.com](https://govt-scheme-recommender.onrender.com)

A full-stack, data-driven web platform designed to bridge the awareness gap in citizen welfare delivery. The system evaluates citizen demographic, social, and economic attributes against a dataset of **4,670+ real Indian government schemes** (sourced from *myScheme.gov.in*) and generates ranked, personalized scheme recommendations using a hybrid AI matching engine.

---

## 🌟 Key Features

- **Personalized Demographic Profiling**: Dynamic multi-parameter intake covering state, age, gender, caste category, annual income, occupation, BPL status, and special affirmative criteria.
- **Hybrid AI Recommendation Engine**:
  - **TF-IDF & Cosine Similarity**: High-dimensional text vectorization (unigrams + bigrams) analyzing scheme descriptions, eligibility text, and benefits.
  - **Demographic Rule Engine**: Weighted heuristics boosting schemes tailored to specific user occupations, states, and social welfare segments.
  - **Composite Scoring**: Balanced combination prioritizing relevance while eliminating false positives.
- **Multilingual Citizen Accessibility**: Seamless, real-time client-side translation across **13 official Indian languages** (Hindi, Bengali, Marathi, Telugu, Tamil, Urdu, Gujarati, Kannada, Malayalam, Odia, Punjabi, Assamese, and English).
- **"More Like This" Similarity Engine**: Content-based filtering on individual scheme pages to discover related alternative schemes.
- **Structured Data Pipeline**: Cleans and standardizes raw unstructured policy text into clear eligibility criteria, bulleted application steps, and document checklists.
- **Citizen Dashboard**: Bookmark, track, and review saved schemes.
- **Enterprise-Grade Admin Panel**: Styled via Jazzmin with role-based access control (RBAC) and audit-ready data tables.

---

## 🛠️ Tech Stack & Architecture

- **Backend**: Python 3.11+, Django 5.x
- **Machine Learning & NLP**: Scikit-Learn (TF-IDF Vectorizer, Cosine Similarity), NumPy, Pandas
- **Frontend**: Django Templates, Bootstrap 5, Bootstrap Icons, Custom CSS3
- **Database**: SQLite3 (Optimized indexing over 4,670 records)
- **Production Server**: Gunicorn, WhiteNoise

---

## 🚀 Local Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ridarasheed/govt-scheme-recommender.git
   cd govt-scheme-recommender
