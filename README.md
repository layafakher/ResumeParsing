# 📄 Resume Parsing System — SmartoryAI

**Automated Resume Extraction & Structuring Using NLP + LLMs**

## 📌 Overview

This project is part of my work at **SmartoryAI**, where I developed an automated resume-parsing pipeline using **Natural Language Processing (NLP)** and **Large Language Models (LLMs)**. The system extracts structured information—such as *skills, education, work experience, projects, and personal details*—from unstructured and diverse resume formats.

The goal of this project is to help HR teams and applicant-tracking systems efficiently process candidate resumes and standardize their profiles for downstream matching and ranking tasks.

---

## 🚀 Key Features

### ✔ **LLM-based structured extraction**

Uses advanced language models to interpret the content of resumes beyond simple keyword matching.

### ✔ **Flexible input formats**

Supports resumes in **PDF, DOCX, TXT**, and text-extracted formats.

### ✔ **Skill & Entity Extraction**

Automatically extracts:

* Personal information
* Education (degree, school, dates)
* Work experience (role, company, responsibilities)
* Technical + soft skills
* Projects & publications

### ✔ **Normalization Pipeline**

Maps extracted fields into a unified schema for consistency across candidates.

### ✔ **Error Handling & Robustness**

Handles resumes with:

* Mixed formatting
* Tables and complex layouts
* Non-standard section titles
* Missing or incomplete information

---

## 🧠 Technologies Used

* **Python**
* **LLM APIs (OpenAI / Claude / Llama depending on configuration)**
* **spaCy / NLTK** for preprocessing
* **Regex-based fallback extractors**
* **Pandas** for structured output
* **FastAPI (optional)** for API endpoint integration

---

## 📂 Project Structure

```
resume-parser/
│
├── notebooks/
│   └── Test_Apply_Service.ipynb        # Main parsing workflow
│
├── src/
│   ├── extractor.py                    # LLM and NLP-based extraction functions
│   ├── preprocessing.py                # Cleaning + text normalization
│   ├── schema.py                       # Unified candidate schema
│   ├── utils.py                        # Helper utilities
│   └── api.py (optional)               # FastAPI endpoint for integration
│
├── sample_resumes/                     # Test resumes (PDF, DOCX, TXT)
└── README.md
```

---

## 🧪 How It Works

### **1. Resume ingestion**

The resume is uploaded → converted to raw text using PDFMiner, PyMuPDF, or DOCX parsers.

### **2. Preprocessing**

Cleaning, removing artifacts, section detection.

### **3. LLM-Based Parsing**

Text is passed to an LLM with a structured prompt template that requests JSON-formatted output.

### **4. Normalization**

Maps extracted fields into a standardized schema to make downstream processing consistent.

### **5. Output Generation**

Returns the structured results as:

* JSON
* CSV
* Pandas dataframe

---

## 📑 Example Output

```json
{
  "name": "John Doe",
  "email": "johndoe@gmail.com",
  "phone": "+1 773-123-4567",
  "education": [
    {
      "degree": "M.S. in Computer Science",
      "institution": "Illinois Institute of Technology",
      "years": "2024–2026"
    }
  ],
  "experience": [
    {
      "role": "NLP Engineer",
      "company": "SmartoryAI",
      "description": "Developed automated resume parsing system using LLMs."
    }
  ],
  "skills": ["Python", "NLP", "Machine Learning", "LLMs", "FastAPI", "SQL"]
}
```

---

## 🎯 Applications

* Applicant Tracking Systems (ATS)
* HR automation platforms
* Candidate skill-matching systems
* Workforce analytics

---

## 📈 Future Enhancements

* Confidence scoring for extracted fields
* Ranking candidates based on semantic skill relevance
* Multi-language resume support
* Integration with RAG (Retrieval-Augmented Generation)

---

## 👩‍💻 Author

**Laya Fakher**
NLP & Machine Learning Engineer
SmartoryAI — Istanbul, Turkey


