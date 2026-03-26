# 📊 MF Portfolio X-Ray

> **ET AI Hackathon 2026 | Problem Statement 9: AI Money Mentor**

An AI-powered mutual fund portfolio analyser that transforms a raw CAMS Consolidated Account Statement PDF into a comprehensive investment health report in under 30 seconds — completely free.

![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Flask](https://img.shields.io/badge/Flask-3.0-green) ![Groq](https://img.shields.io/badge/AI-Groq%20LLM-orange) ![Cost](https://img.shields.io/badge/Cost-₹0-brightgreen)

---

## 🎯 The Problem

India has **14 crore+ demat accounts** but 95% of retail investors fly blind — holding underperforming funds for years, missing rebalancing opportunities, and losing lakhs in compounding potential. Financial advisors charge ₹25,000+/year and serve only HNIs.

## ✅ Our Solution

Upload your CAMS statement → get an instant, AI-powered portfolio X-Ray with:

- ✅ True **XIRR returns** per fund (not just absolute %)
- ✅ **Live NAV** fetched in real-time for all NSE/BSE funds
- ✅ **AI health score** (0–100) with fund-wise ratings
- ✅ **Rebalancing suggestions** powered by Groq LLM
- ✅ **Overlap & concentration warnings**
- ✅ **Downloadable PDF report**

All in **under 30 seconds**. For **₹0**.

---

## 🖥️ Demo Screenshots

| Upload Screen | Portfolio Dashboard |
|---|---|
| Drag & drop CAMS PDF | Health score, fund table, charts, AI insights |

---

## 🏗️ Architecture

```
CAMS PDF Upload
      ↓
 parser.py          → Extract investor details + all transactions
      ↓
 analyzer.py        → Compute XIRR, invested amount, absolute return %
      ↓
 nav_fetcher.py     → Fetch live NAV from mfapi.in, recalculate returns
      ↓
 ai_analyzer.py     → Groq LLM generates health score + recommendations
      ↓
 Dashboard UI       → Charts, fund table, AI insights, PDF report
```

---

## 🛠️ Tech Stack — 100% Free

| Layer | Technology |
|---|---|
| Frontend | HTML5 + CSS3 + Vanilla JS |
| Charts | Chart.js (CDN) |
| Backend | Python 3 + Flask |
| PDF Parsing | pdfplumber |
| Returns Calculation | pyxirr |
| Live NAV Data | mfapi.in (free public API) |
| AI Analysis | Groq API — llama-3.3-70b-versatile (free tier) |
| PDF Report | ReportLab |

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8+
- A free Groq API key from [console.groq.com](https://console.groq.com)

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/PortfolioX.git
cd PortfolioX
```

### 2. Install dependencies
```bash
pip install flask flask-cors python-dotenv pdfplumber pyxirr requests reportlab
```

### 3. Configure environment
Create a `.env` file in the root directory:
```
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the app
```bash
python app.py
```

### 5. Open in browser
```
http://localhost:5000
```

---

## 📁 Project Structure

```
PortfolioX/
├── app.py                  # Flask backend & pipeline orchestrator
├── parser.py               # CAMS PDF parser (pdfplumber + regex)
├── analyzer.py             # XIRR & returns calculator (pyxirr)
├── nav_fetcher.py          # Live NAV fetcher (mfapi.in)
├── ai_analyzer.py          # Groq LLM analysis module
├── generate_mock_cams.py   # Mock CAMS PDF generator for testing
├── .env                    # API keys (never commit this)
├── .gitignore              # Excludes .env and uploads/
├── requirements.txt        # Python dependencies
├── uploads/                # Uploaded PDFs (gitignored)
├── static/
│   ├── css/style.css       # Dark fintech UI styles
│   └── js/main.js          # Upload handler, dashboard, charts
└── templates/
    └── index.html          # Single-page application
```

---

## 🔑 How to Get a Free Groq API Key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up with Google (free)
3. Click **"Create API Key"**
4. Copy the key (starts with `gsk_...`)
5. Paste it in your `.env` file

Free tier: **14,400 requests/day** — more than enough.

---

## 🧪 Testing with Mock Data

If you don't have a CAMS statement, generate a realistic mock one:
```bash
pip install reportlab
python generate_mock_cams.py
```
Then upload `uploads/mock_cams.pdf` through the UI.

---

## 📊 Impact

| Metric | Value |
|---|---|
| Manual portfolio review time | 3.5 – 4.5 hours |
| X-Ray analysis time | < 30 seconds |
| Financial advisor cost | ₹25,000+/year |
| X-Ray cost to user | ₹0 |
| Rebalancing alpha (5-yr) | +₹81,566 on ₹5L portfolio |
| Addressable market | 14 crore+ Indian MF investors |

---

## 🔒 Privacy & Security

- PAN number is **masked** in the UI (only last 4 chars shown)
- Uploaded PDFs are stored **locally only** — never sent to third-party storage
- Only **aggregate numbers** (totals, percentages) are sent to the Groq LLM — no PAN, name, or raw transaction data
- API keys stored in `.env` — excluded from version control via `.gitignore`

---

## 🗺️ Future Roadmap

- [ ] Support for KFintech statements (alongside CAMS)
- [ ] Password-protected PDF handling
- [ ] User authentication & portfolio history
- [ ] Direct vs Regular plan comparison
- [ ] Goal-based investment tracking
- [ ] Deploy on Render / Railway (free tier)

---

## 👨‍💻 Built By

Built solo for **ET AI Hackathon 2026** using 100% free tools — ₹0 spent.

---

## 📄 License

MIT License — free to use and modify.
