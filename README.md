# ChronoRAG - Temporal-Aware RAG System

A **Retrieval-Augmented Generation (RAG)** system with built-in **temporal awareness** that tracks how information changes over time. ChronoRAG prioritizes recent sources, flags outdated information, and shows fact evolution probability.

![ChronoRAG Demo](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Next.js](https://img.shields.io/badge/Next.js-16-black)

## 🌟 Features

- **⏰ Temporal Weighting**: Automatically prioritizes recent information based on content type
- **📊 Fact Evolution Tracking**: Visualizes how likely information is to have changed over time
- **🔍 Smart Source Ranking**: Combines semantic similarity with recency scores
- **⚠️ Outdated Detection**: Flags sources older than 90 days with warnings
- **🌐 RSS Auto-Scraping**: Continuously fetches latest news from tech, finance, and AI sources
- **🎨 Modern UI**: Beautiful dark-mode interface with glassmorphism effects

## 🏗️ Architecture

```
ChronoRAG/
├── backend/          # FastAPI + PostgreSQL + Groq
│   ├── app/
│   │   ├── api/      # REST endpoints
│   │   ├── core/     # Temporal decay logic
│   │   ├── db/       # Database models
│   │   ├── services/ # RAG, scraper, vector store
│   │   └── tasks/    # Background scheduler
│   └── requirements.txt
└── frontend/         # Next.js 16 + TypeScript
    ├── src/
    │   ├── app/      # Pages
    │   ├── components/ # React components
    │   └── store/    # Zustand state
    └── package.json
```

## 🚀 Quick Start

### Prerequisites
- **Python 3.11+**
- **Node.js 18+**
- **PostgreSQL 16+**
- **Groq API Key** ([Get one free](https://console.groq.com/keys))

### 1. Clone the Repository
```bash
git clone https://github.com/Harsh012-v/ChronoRAG.git
cd ChronoRAG
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment (Python 3.11 recommended)
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Configure environment
cp .env.example .env
# Edit .env with your credentials

# Initialize database
python -m app.db.init_db

# Start backend
uvicorn app.main:app --reload
```

### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

### 4. Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## ⚙️ Configuration

### Environment Variables

Create `backend/.env`:
```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/chronorag
GROQ_API_KEY=gsk_your_actual_key_here
REDIS_URL=redis://localhost:6379/0
CHROMA_DB_PATH=./chroma_db
```

### Temporal Decay Functions

ChronoRAG uses different decay rates based on content type:

| Content Type | Decay Function | Half-Life |
|-------------|---------------|-----------|
| Tech News   | Fast Decay    | 7 days    |
| Finance     | Fast Decay    | 7 days    |
| AI Research | Medium Decay  | 30 days   |
| General News| Medium Decay  | 30 days   |

## 📖 Usage Examples

### Test Queries (Demonstrating Temporal Features)

**Fast-Changing Information:**
- "What is the latest version of Python?"
- "What's the current price of Bitcoin?"
- "Who is the CEO of Twitter/X?"

**Technical Knowledge:**
- "Explain how RAG systems work"
- "What are the best practices for API design?"

**Comparative Analysis:**
- "Compare Python and JavaScript for AI development"

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **PostgreSQL** - Relational database
- **SQLAlchemy** - ORM
- **Groq** - LLM inference (Llama 3.3 70B)
- **spaCy** - NLP for fact extraction
- **APScheduler** - Background task scheduling

### Frontend
- **Next.js 16** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS 4** - Styling
- **Zustand** - State management
- **Recharts** - Data visualization
- **Axios** - HTTP client

## 🚢 Deployment

### Backend (Railway/Render)
1. Set environment variables
2. Use `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. Ensure PostgreSQL database is provisioned

### Frontend (Vercel)
1. Set `NEXT_PUBLIC_API_URL` to your backend URL
2. Deploy with `npm run build`

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- **Groq** for fast LLM inference
- **Meta** for Llama models
- **RSS Feed Providers** (TechCrunch, Wired, ArXiv, etc.)

## 📧 Contact

**Harsh Verma** - [@Harsh012-v](https://github.com/Harsh012-v)

Project Link: [https://github.com/Harsh012-v/ChronoRAG](https://github.com/Harsh012-v/ChronoRAG)

---

⭐ **Star this repo** if you find it useful!
