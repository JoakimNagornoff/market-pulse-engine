# 🚀 Market Pulse Engine

> A modular market intelligence platform for collecting, processing and analyzing financial and cryptocurrency news.

Market Pulse Engine is built with scalability and maintainability in mind. Rather than simply aggregating news, the project provides a processing pipeline where articles flow through independent processors, making it easy to extend the platform with AI-powered analysis, sentiment detection, keyword extraction and additional data sources.

---

## ✨ Features

- Modular source architecture
- RSS feed support
- Web scraper support
- Processing pipeline
- Article normalization
- Duplicate detection
- Article sorting
- In-memory caching
- REST API built with Flask

---

## 🏗️ Architecture

The project follows a modular architecture where every component has a single responsibility.

```text
Sources
    │
    ▼
Source Manager
    │
    ▼
Processing Context
    │
    ▼
Processing Pipeline
 ├── Normalize
 ├── Deduplicate
 ├── Sort
    │
    ▼
REST API
    │
    ▼
Frontend
```

Each processor is independent, making it easy to add new functionality without modifying existing code.

Examples of future processors:

- AI Summary Processor
- Sentiment Processor
- Keyword Extraction
- Entity Recognition
- Market Signal Detection

---

## 📁 Project Structure

```text
market-pulse-engine/

├── backend/
│   ├── managers/
│   ├── models/
│   ├── processors/
│   ├── routes/
│   ├── services/
│   └── sources/
│
├── frontend/
│
├── docs/
│
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🛠️ Tech Stack

### Backend

- Python
- Flask
- Feedparser
- BeautifulSoup

### Frontend

- React
- Vite

### Architecture

- Pipeline Pattern
- Manager Pattern
- Domain Models
- Processing Context
- Clean Modular Design

---

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/<your-username>/market-pulse-engine.git
```

Backend:

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

---

## 🗺️ Roadmap

### Completed

- [x] Modular source architecture
- [x] Processing pipeline
- [x] RSS integration
- [x] Web scraper integration
- [x] Processing Context
- [x] Article normalization
- [x] Duplicate removal
- [x] Sorting pipeline

### In Progress

- [ ] Additional RSS sources
- [ ] Additional web scrapers
- [ ] Better error handling
- [ ] Architecture documentation

### Planned

- [ ] AI article summaries
- [ ] Sentiment analysis
- [ ] Keyword extraction
- [ ] PostgreSQL support
- [ ] Docker
- [ ] CI/CD
- [ ] User authentication
- [ ] Market dashboards
- [ ] ETF and macroeconomic news
- [ ] Alert system

---

## 🤝 Contributing

Contributions, ideas and discussions are always welcome.

If you'd like to improve the project, feel free to open an issue or submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.
