# 📄 AI Resume Analyzer

An AI-powered Resume Analyzer built using **FastAPI, Streamlit, Python, and Machine Learning**. This application analyzes resumes against job descriptions, calculates a match score using TF-IDF and Cosine Similarity, and identifies missing keywords to help candidates understand how well their resumes align with job requirements.

## 🚀 Live Demo

- **Backend API:** https://ai-resume-analyzer-v29u.onrender.com
- **API Documentation:** https://ai-resume-analyzer-v29u.onrender.com/docs
- **Frontend:** Add your Streamlit Community Cloud URL after deployment.

## ✨ Features

- **Resume Upload:** Upload resumes in PDF format.
- **PDF Text Extraction:** Extract resume content using PyMuPDF.
- **Job Description Analysis:** Compare resume content with job descriptions.
- **Match Score:** Calculate resume and job description similarity as a percentage.
- **Missing Keywords:** Identify keywords present in the job description but missing from the resume.
- **REST API:** Backend developed using FastAPI.
- **Interactive Interface:** User-friendly frontend developed using Streamlit.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| Streamlit | Frontend development |
| PyMuPDF | PDF text extraction |
| Scikit-learn | TF-IDF and Cosine Similarity |
| Requests | API communication |
| Uvicorn | ASGI server |
| Git & GitHub | Version control |
| Render | Backend deployment |
| Streamlit Cloud | Frontend deployment |

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── backend/
│   ├── main.py
│   ├── utils.py
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/DharanidharKola/AI-Resume-Analyzer.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Resume-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Backend Dependencies

```bash
pip install -r backend/requirements.txt
```

### 5. Start the FastAPI Backend

Run from the project root:

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Install Frontend Dependencies

Open another terminal:

```bash
pip install -r frontend/requirements.txt
```

### 7. Configure Frontend

Create a `.streamlit/secrets.toml` file in the project root:

```toml
BACKEND_URL = "http://127.0.0.1:8000"
```

### 8. Run Streamlit

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/upload` | Upload and extract resume PDF text |
| POST | `/analyze` | Analyze resume against job description |

### Resume Analysis API

**Endpoint:**

```text
POST /analyze
```

**Request Body:**

```json
{
  "resume_text": "Python, SQL, Machine Learning...",
  "job_description": "Looking for a Python Developer..."
}
```

**Sample Response:**

```json
{
  "match_score": 75.5,
  "missing_keywords": [
    "docker",
    "aws",
    "fastapi"
  ]
}
```

## 🧠 How It Works

1. User uploads a resume in PDF format.
2. FastAPI receives the uploaded PDF.
3. PyMuPDF extracts the text from the resume.
4. User enters the target job description.
5. TF-IDF converts resume and job description text into numerical vectors.
6. Cosine Similarity calculates the similarity score.
7. The application identifies missing keywords.
8. Streamlit displays the match percentage and missing keywords.

## 📊 Matching Algorithm

The application uses:

- **TF-IDF (Term Frequency-Inverse Document Frequency):** Converts text into numerical feature vectors.
- **Cosine Similarity:** Measures similarity between the resume and job description vectors.

The similarity score is converted into a percentage.

## ☁️ Deployment

**Backend – Render**

The FastAPI application is deployed on Render.

Start command:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

**Frontend – Streamlit Community Cloud**

The Streamlit frontend is deployed separately and communicates with the backend through the `BACKEND_URL` secret.

## 🔮 Future Enhancements

- LLM-powered resume analysis.
- Automatic skill extraction and categorization.
- Resume improvement recommendations.
- ATS-friendly resume evaluation.
- Job-specific skill gap analysis.
- Downloadable resume analysis reports.
- Resume ranking and candidate comparison.

## 👨‍💻 Author

**Dharanidhar Kola**

Generative AI | Agentic AI | Data Science | Python

- GitHub: https://github.com/DharanidharKola

---

⭐ If you find this project useful, consider giving it a star!

