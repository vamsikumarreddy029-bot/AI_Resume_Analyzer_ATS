
# 📄 **AI Resume Analyzer – Full ATS System (A–Z)**

A complete end-to-end **AI-powered ATS Resume Analyzer** built using **Python, Streamlit, LangChain, and OpenAI**.
This system allows users to upload their **PDF/DOCX resumes**, analyzes them like real ATS software, matches them with a Job Description, calculates an **ATS score**, and generates an **improved resume** using GPT-4o-mini.

---

# 🚀 **Features**

### **✔ Module 1 — Resume Reader (PDF/DOCX Extraction)**

* Upload PDF/DOCX files
* Extract raw text exactly like ATS systems
* Convert resume into machine-readable format

### **✔ Module 2 — Resume Analyzer**

* Automatic extraction of:

  * Skills
  * Experience
  * Projects
  * Summary
  * Education
* Keyword-based parsing similar to ATS engines

### **✔ Module 3 — Job Description Reader**

* Paste any Job Description
* System extracts required skills and keywords automatically

### **✔ Module 4 — Keyword Matching**

* Matches resume skills with JD skills
* Shows:

  * Matched keywords
  * Missing keywords
* Helps optimize resumes for specific roles

### **✔ Module 5 — ATS Score Calculator**

* Generates score out of **100**
* Based on:

  * Skill match
  * Keyword density
  * JD alignment
* HR-style feedback messages

### **✔ Module 6 — AI Resume Enhancer**

* Uses **OpenAI GPT-4o-mini**
* Generates:

  * Improved resume
  * Professional summary
  * Experience bullets
  * Missing skill integration

---

# 🧠 **Tech Stack**

| Component    | Technology         |
| ------------ | ------------------ |
| Frontend UI  | Streamlit          |
| Backend      | Python             |
| AI Model     | OpenAI GPT-4o-mini |
| AI Framework | LangChain          |
| PDF Reader   | PyPDF2             |
| DOCX Reader  | python-docx        |
| Environment  | .env + dotenv      |

---

# 📂 **Project Structure**

```
AI-Resume-Analyzer-ATS/
│── app.py
│── README.md
│── requirements.txt
│── .env           # contains API key (not uploaded)
│── .gitignore     # hides .env
│── assets/        # screenshots (optional)
```

---

# 🔧 **Installation & Setup**

### 1️⃣ Clone the repo

```
git clone https://github.com/<your-username>/AI-Resume-Analyzer-ATS.git
cd AI-Resume-Analyzer-ATS
```

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Add your OpenAI API key

Create a file named `.env`:

```
OPENAI_API_KEY=your_key_here
```

### 4️⃣ Run the app

```
streamlit run app.py
```

---

# 🖼️ **Usage Flow**

1. Upload your resume (PDF or DOCX)
2. System extracts the ATS-readable text
3. Resume Analyzer identifies:

   * Skills
   * Experience lines
   * Projects
   * Education
4. Paste the Job Description
5. System generates:

   * Matched skills
   * Missing keywords
   * ATS Score
6. Click **AI Improve Resume**
7. A fully improved resume will be generated

---

# ⭐ **Screenshots (Optional)**

Add inside `assets/` and link them here:

```
![Module 1](assets/module1.png)
![Module 2](assets/module2.png)
```

---

# 🔮 **Future Enhancements**

* Downloadable PDF of improved resume
* Multi-page resume support
* Advanced NLP-based keyword detection
* LinkedIn Job URL parsing
* Auto-format resume into modern template

---

# 🤝 **Contributions**

Pull requests are welcome!
For major changes, please open an issue first to discuss.

---

# ❤️ **Acknowledgments**

This project uses:

* Streamlit
* PyPDF2
* python-docx
* LangChain
* OpenAI GPT-4o-mini

---

# 📬 **Contact**

If you'd like help building AI-powered resume tools, feel free to reach out!

---

