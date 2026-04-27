# Local Business Review Summariser

An AI-powered web application that analyzes customer reviews of local businesses and generates concise summaries, pros, and cons using LLMs.

---

##  Features

-  Analyze reviews of any business  
-  Supports business + location queries  
-  Compare multiple businesses  
-  LLM-based summarization (Groq / LLaMA)  
-  Sentiment analysis (positive vs negative)  
-  Full-stack app (React + Flask)  

---

##  Project Structure

```
project-root/
│
├── backend/
│   ├── app/
│   │   └── app.py
│   ├── agent/
│   │   └── agent.py
│   ├── pipeline/
│   │   ├── data_loader.py
│   │   ├── preprocess.py
│   │   ├── sentiment.py
│   │   └── summarizer.py
│   ├── data/
│   │   └── cleaned_yelp_data.csv
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   └── App.js
│   └── package.json
│
└── README.md
```

---

##  Setup Instructions

###  1. Clone the repository

```bash
git clone https://github.com/your-username/Local_Business_Review_Summariser.git
cd Local_Business_Review_Summariser
```

---

##  Backend Setup (Flask)

```bash
cd backend
python -m venv venv
```

### Activate environment

**PowerShell:**
```bash
.\venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create `.env` file

```
GROQ_API_KEY=your_api_key_here
```

### Run backend

```bash
python app/app.py
```

 Backend runs at:  
http://127.0.0.1:5000

---

##  Frontend Setup (React)

```bash
cd frontend
npm install
npm start
```

 Frontend runs at:  
http://localhost:3000

---

##  How It Works

1. User enters a query  
2. LLM extracts:
   - Business name  
   - Location  
   - Intent (compare / best / summary)  
3. Reviews are fetched from dataset  
4. Preprocessing + sentiment analysis  
5. LLM generates final summary  

---

##  Tech Stack

- Frontend: React.js  
- Backend: Flask (Python)  
- LLM: Groq (LLaMA 3.1)  
- Data Processing: Pandas, NLTK  
- Fuzzy Matching: RapidFuzz  

---


##  Example Queries

- How is Cafe Amsterdam?  
- Best chicken in New York  
- Compare K Soul Chicken vs Rowdy Rooster  
- Reviews of restaurants in Dallas  

---
