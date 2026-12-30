<<<<<<< HEAD
# multi-agent-ai-data-analyst
Multi-Agent AI Data Analyst using LangGraph, Groq, Python and Streamlit.
=======
# Multi-Agent AI Data Analyst

An LLM-powered multi-agent analytics application that analyses customer data, identifies potential churn risks, detects early warning signals, and generates personalised customer retention strategies.

Built using **Python, LangGraph, Groq, Pydantic, Pandas, and Streamlit**.

## Project Overview

Customer churn is a major challenge for telecom businesses. Identifying customers who may discontinue their services and understanding the reasons behind their behaviour can help businesses take proactive retention measures.

This project demonstrates a Generative AI-based multi-agent system that analyses customer information and generates actionable business insights through specialised AI agents.

Instead of relying on a traditional machine learning churn classifier, the application uses a hosted Large Language Model (LLM) to reason over customer attributes and generate structured analytical reports.

## Key Features

- Multi-agent AI architecture using LangGraph.
- Customer churn risk assessment.
- Early warning signal detection.
- AI-generated customer retention recommendations.
- Consolidated executive analysis and reporting.
- Interactive Streamlit dashboard.
- Customer-level data exploration and filtering.
- Interactive charts and visualisations using Plotly.
- Structured AI responses validated using Pydantic.
- Hosted LLM inference through the Groq API.

## Multi-Agent Architecture

The application consists of four specialised AI agents orchestrated through LangGraph.

### 1. Churn Risk Assessment Agent

Analyses customer attributes and generates:

- Indicative churn risk score (0–100).
- Risk classification: Low, Medium or High.
- Reasoning behind the assessment.
- Key risk factors.
- Positive customer indicators.

### 2. Early Warning Detection Agent

Identifies potential early warning signals, including:

- Declining customer usage.
- Frequent customer complaints.
- Late payment patterns.
- Low customer satisfaction.
- Other concerning customer behaviour.

### 3. Retention Strategy Agent

Generates personalised retention recommendations based on customer information and identified risk factors.

Examples include:

- Targeted discounts and promotional offers.
- Customer engagement initiatives.
- Technical support improvements.
- Personalised service plans.
- Proactive customer outreach.

### 4. Supervisor / Executive Reporting Agent

Combines the outputs from the previous agents and generates a consolidated report containing:

- Overall customer assessment.
- Important risk observations.
- Recommended retention actions.
- Executive-level business insights.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| LangGraph | Multi-agent orchestration |
| Groq API | Hosted LLM inference |
| Pydantic | Structured output validation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive web application |
| Plotly | Interactive data visualisation |
| Python-dotenv | Environment variable management |

## Project Structure

```text
multi-agent-ai-data-analyst/
│
├── app.py                 # Streamlit application
├── agents.py              # Multi-agent workflow
├── schemas.py             # Pydantic data schemas
├── groq_client.py         # Groq API integration
├── data_generator.py      # Synthetic dataset generation
├── requirements.txt       # Project dependencies
├── .env.example           # Environment configuration template
├── .gitignore             # Git ignored files
├── README.md              # Project documentation
│
└── data/
    └── customers.csv      # Generated customer dataset
```

## Dataset Description

The project uses synthetic telecom customer data generated using Python.

The dataset includes the following attributes:

| Feature | Description |
|---|---|
| customer_id | Unique customer identifier |
| tenure_months | Customer tenure |
| monthly_charges | Monthly subscription charges |
| total_charges | Total customer charges |
| contract_type | Customer contract category |
| internet_service | Internet service type |
| tech_support | Technical support subscription |
| complaints_last_90d | Recent customer complaints |
| usage_drop_pct | Percentage decrease in usage |
| late_payments_last_6m | Recent late payment count |
| satisfaction_score | Customer satisfaction score |

**Important:** The generated dataset does not contain a predefined churn target column. The AI agents analyse customer attributes and generate indicative risk assessments rather than predicting against historical churn labels.

## Installation and Setup

### Prerequisites

- Python 3.11
- Git
- Visual Studio Code
- Groq API account and API key

### 1. Clone the repository

```bash
git clone https://github.com/Sumit2514/multi-agent-ai-data-analyst.git
```

### 2. Navigate to the project directory

```bash
cd multi-agent-ai-data-analyst
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Replace the API key with your own Groq API key and ensure the selected model is available to your account.

Never commit the `.env` file to GitHub.

### 6. Generate the synthetic dataset

```bash
python data_generator.py
```

### 7. Launch the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Application Workflow

1. Generate or load the synthetic customer dataset.
2. Explore customer information through the Streamlit dashboard.
3. Select a customer for AI analysis.
4. Run the multi-agent LangGraph workflow.
5. Receive churn risk assessment and early warning signals.
6. Generate personalised retention recommendations.
7. View the consolidated executive report.

## Limitations

- The churn risk score is an LLM-generated indicative assessment, not a statistically calibrated churn probability.
- The system is not trained on historical customer churn outcomes.
- LLM responses may vary between executions.
- AI-generated recommendations should be reviewed before being used for actual customer decisions.
- The current project is intended as a learning and demonstration application, not a validated production churn prediction system.

## GitHub Repository

Repository: [Multi-Agent AI Data Analyst](https://github.com/Sumit2514/multi-agent-ai-data-analyst)

Feature branch: `feature/multi-agent-ai-analyst`

## Author

Developed as a hands-on Generative AI and multi-agent analytics project to explore LLM-based data analysis, agent orchestration, structured AI outputs, and interactive business intelligence applications.
>>>>>>> feature/multi-agent-ai-analyst
