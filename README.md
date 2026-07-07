# moneymind
An AI-powered personal finance tracker that analyzes bank statements locally, categorizes spending, provides intelligent financial insights, and helps users achieve savings goals using locally hosted LLMs.
# MoneyMind

> AI-powered personal finance analysis with local LLMs.

MoneyMind is a privacy-first personal finance platform that transforms bank statements into actionable financial insights. By combining transaction analysis with locally hosted large language models (LLMs), MoneyMind helps users understand spending habits, identify saving opportunities, and make informed financial decisions—without sending sensitive financial data to external AI services.

---

## Key Features

### Current (V1)

* Upload bank statement PDFs
* Automatic transaction extraction
* Expense categorization
* Spending summary dashboard
* AI-generated financial insights using a locally hosted LLM
* Local-first architecture for enhanced privacy

### Planned

* Financial Health Score
* Goal-based savings planner
* Monthly spending forecasts
* Personalized budgeting recommendations
* Conversational AI financial assistant
* Multi-bank statement support
* Investment tracking
* Recurring expense detection
* Subscription management
* User authentication and cloud sync

---

## Why MoneyMind?

Most finance applications answer:

> **"Where did my money go?"**

MoneyMind aims to answer:

* Why are you overspending?
* Which habits are preventing you from reaching your goals?
* What changes will have the biggest financial impact?
* How long until you can afford your next major purchase?
* What spending patterns should you pay attention to?

Rather than acting as a budgeting tool, MoneyMind is designed to function as an AI-powered financial analyst.

---

## Architecture

```text
                        +----------------------+
                        |  Bank Statement PDF  |
                        +----------+-----------+
                                   |
                                   v
                      +-------------------------+
                      |   PDF Parsing Engine    |
                      +-----------+-------------+
                                  |
                                  v
                     +---------------------------+
                     | Transaction Normalization |
                     +-----------+---------------+
                                 |
                                 v
                       +---------------------+
                       | SQLite Database     |
                       +----------+----------+
                                  |
             +--------------------+--------------------+
             |                                         |
             v                                         v
+---------------------------+          +----------------------------+
| Analytics Engine          |          | Local LLM (Ollama)         |
| - Spending Trends         |          | - Financial Analysis       |
| - Categories              |          | - Recommendations          |
| - Cash Flow               |          | - Goal Planning            |
+-------------+-------------+          +-------------+--------------+
              \                             /
               \                           /
                +------------+------------+
                             |
                             v
                  +------------------------+
                  | Web Dashboard / API    |
                  +------------------------+
```

---

## Tech Stack

### Backend

* Python
* FastAPI
* SQLAlchemy
* SQLite (PostgreSQL planned)

### AI

* Ollama
* Local Open-Weight Language Models
* Prompt Engineering
* Retrieval-Augmented Generation (planned)

### Data Processing

* PyMuPDF
* Pandas

### Frontend

* HTML
* CSS
* JavaScript

Future versions may migrate to React.

---

## Roadmap

### Version 1

* [ ] Upload bank statement PDFs
* [ ] Extract transactions
* [ ] Store transactions in SQLite
* [ ] Categorize expenses
* [ ] Generate AI financial summaries
* [ ] Basic dashboard

### Version 2

* [ ] Interactive analytics dashboard
* [ ] Spending trends
* [ ] Category breakdowns
* [ ] Budget tracking
* [ ] Search and filtering

### Version 3

* [ ] Goal planning
* [ ] Savings recommendations
* [ ] Financial Health Score
* [ ] Spending forecasts
* [ ] Subscription detection
* [ ] AI financial assistant

### Future

* [ ] Multi-user support
* [ ] Investment portfolio tracking
* [ ] Mobile application
* [ ] Real-time transaction ingestion
* [ ] Multi-model AI support
* [ ] Self-hosted deployment with Docker

---

## Privacy

MoneyMind follows a **local-first** philosophy.

* Financial documents remain on the user's machine.
* AI analysis is performed using locally hosted language models.
* No financial information is transmitted to third-party AI providers by default.

---

## Project Goals

MoneyMind is being developed as an exploration of:

* AI-assisted financial analysis
* Local LLM integration
* Backend system design
* Document processing pipelines
* AI-powered automation
* Modern Python development

---

## Contributing

Contributions, feature requests, and discussions are welcome.

If you'd like to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a pull request.

---

