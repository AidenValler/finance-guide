# Finance Guide

Finance Guide is a personal finance management application that helps users track expenses, manage monthly budgets, and understand their spending habits using Generative AI.

The application is built using Streamlit, FastAPI, SQLite, and LangChain with Google Gemini.

## Features

- Set monthly budgets and spending limits for wants.
- Record and categorize transactions into needs and wants.
- View monthly transaction history.
- Track total expenditure and remaining balance.
- Receive warnings when spending limits are reached or exceeded.
- Ask an AI assistant questions based on financial records and monthly budgets.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend interface |
| FastAPI | Backend API |
| SQLite | Database management |
| Pandas | Financial data processing |
| LangChain | Generative AI integration |
| Google Gemini | AI-powered financial insights |
| Python-dotenv | Environment variable management |

## Project Structure

```text
Finance_Guide/
├── app.py
├── backend.py
├── database.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

- `app.py` — Streamlit frontend and Generative AI integration.
- `backend.py` — FastAPI endpoints for budget and transaction management.
- `database.py` — SQLite database configuration and connection.
- `.env.example` — Environment variable template.
- `requirements.txt` — Required Python dependencies.

## Installation and Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project directory and add your Google Gemini API key.

```env
GOOGLE_API_KEY=your_api_key
```

Refer to `.env.example` for the required environment variables.

### 3. Start the Backend

```bash
python -m uvicorn backend:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

### 4. Start the Frontend

Open another terminal and run:

```bash
python -m streamlit run app.py
```

## Generative AI Integration

Finance Guide integrates Google Gemini through LangChain to answer questions about financial records.

Transaction history and monthly budgets are retrieved from the SQLite database, processed using Pandas, and provided to the language model as context.

Users can ask questions about their expenses, spending patterns, budgets, and potential saving opportunities.

Financial records are sent to Gemini when an AI question is submitted. AI-generated responses may contain inaccuracies and should be independently verified.

## Future Improvements

- Interactive financial charts and visualizations.
- Transaction editing and deletion.
- Automated monthly financial summaries.
- Export financial reports as CSV.
- Improved AI retrieval and financial analysis.

## Author

Developed by Aiden Valler.

This project was built to gain practical experience in backend development, database management, frontend development, and Generative AI integration.