# Investment Research Screening Platform

## Project Overview

Investment Research Screening Platform is a data-driven analytical application designed to simplify company screening, financial performance comparison, and investment research.

The platform enables users to evaluate companies using key financial and market indicators through an interactive dashboard.

The current application is a functional MVP with future AI integration planned.

## Business Problem

Investment research often requires analyzing large amounts of financial data, comparing multiple companies, and evaluating potential risks.

Manual analysis can be time-consuming and inconsistent.

This platform aims to streamline company screening and provide a structured approach to financial decision-making.

## Key Features

- CSV-based financial data upload
- Interactive company screening
- Financial performance comparison
- Risk assessment
- Company evaluation using financial metrics
- Interactive analytical dashboards
- Built-in sample dataset
- User-friendly research interface

## Key Screening Metrics

| Metric | Purpose |
|--------|---------|
| Revenue Growth | Evaluate company growth |
| EBITDA Margin | Measure operating profitability |
| Debt / EBITDA | Assess financial leverage |
| Market Growth | Evaluate market opportunities |
| Sector | Support industry-based comparison |

## Dataset Format

Users can upload a CSV file containing the following columns:

```csv
Company,Sector,Revenue Growth %,EBITDA Margin %,Debt / EBITDA,Market Growth %
Company A,Technology,18,25,1.5,12
Company B,Healthcare,12,20,2.1,9
Company C,Finance,15,22,1.8,10
```

The application also provides sample data for demonstration and exploration.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Data processing and analytical logic |
| pandas | Data manipulation and financial analysis |
| Streamlit | Dashboard and web interface |
| Git & GitHub | Version control |
| Streamlit Cloud | Application deployment |

## Product Management Approach

The project was designed using a structured product development approach focused on solving user problems and delivering measurable analytical value.

Key activities include:

- Business problem identification
- Product requirement definition
- User story creation
- Feature prioritization
- Product roadmap planning
- Backlog management
- MVP development

## Product Documentation

The repository includes product management documentation covering requirements, user needs, feature planning, and development priorities.

| Document | Description |
|----------|-------------|
| PRD.md | Product requirements and objectives |
| USER_STORIES.md | User requirements and use cases |
| ROADMAP.md | Product development roadmap |
| JIRA_BACKLOG.csv | Feature backlog and task planning |

## Target Users

- Investment Analysts
- Business Analysts
- Financial Researchers
- Portfolio Researchers
- Individual Investors
- Finance Students

## Application Workflow

1. Upload a financial dataset or use the sample data.
2. Process company-level financial information.
3. Evaluate companies using financial and market metrics.
4. Compare company performance and risk indicators.
5. Review analytical results through interactive dashboards.
6. Use the results to support further investment research.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Sushantkumar2601/investment_research_screening.git
```

Navigate to the project directory and install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## Future Roadmap

- AI-powered company research summaries
- Automated investment insights
- Advanced risk assessment models
- Real-time financial data integration
- Sector-specific company benchmarking
- Downloadable research reports
- Personalized screening capabilities

## AI Integration Status

The current MVP uses Python-based analytical logic and financial metrics for company screening.

Generative AI integration is planned for future releases to provide automated research summaries and deeper analytical insights.

The MVP-first approach prioritizes functionality, usability, and cost-effective development.

## Skills Demonstrated

- Product Management
- Investment Research
- Business Analysis
- Data Analytics
- Financial Modeling Concepts
- Python Programming
- Dashboard Development
- Product Roadmap Planning
- Backlog Management
- Feature Prioritization

## Disclaimer

This platform is intended for educational and research purposes only. Screening results should not be considered professional investment recommendations.

## Author

**Sushant Kumar**

- B.Tech in Computer Science and Engineering
- MANIT Bhopal, Batch of 2026
- Former Product Management Intern at Myntra

[GitHub Profile](https://github.com/Sushantkumar2601)

---

If you find this project useful, consider giving the repository a star.
