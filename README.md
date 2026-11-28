# AI Analytics Assistant

An AI-powered data analytics application that allows users to explore retail sales data using natural language. Instead of manually writing SQL queries, users can ask questions in plain English and receive query results, interactive visualizations, and AI-generated business insights.

**Live Demo:** [AI Analytics Assistant](https://ai-analytics-assistant.streamlit.app/)

## Project Overview

The AI Analytics Assistant bridges the gap between business users and databases by converting natural-language questions into SQL queries.

The application connects to a MySQL database containing over **524,000 retail sales records**. It uses Google's Gemini API to generate SQL queries, retrieve relevant data, and explain the results in a business-friendly format.

## Application Screenshots

### Application Homepage
![Application Homepage](screenshots/Screenshot%202026-11-28%20153238.png)

### Query Results
![Query Results](screenshots/Screenshot%202026-11-28%20153442.png)
![Query Results](screenshots/Screenshot%202026-11-28%20153504.png)

### Data Visualization and AI Insights
![Visualization and AI Insights](screenshots/Screenshot%202026-11-28%20153559.png)
![Visualization and AI Insights](screenshots/Screenshot%202026-11-28%20153733.png)
![Visualization and AI Insights](screenshots/Screenshot%202026-11-28%20153753.png)

## Key Features

- **Natural Language to SQL:** Converts user questions into executable SQL queries using Gemini AI.
- **Database Integration:** Connects to a MySQL database to retrieve retail sales information.
- **SQL Validation:** Validates generated queries and restricts execution to SELECT statements.
- **Interactive Data Visualization:** Displays query results through interactive Plotly charts.
- **AI-Generated Insights:** Summarizes findings, highlights patterns, and provides business recommendations.
- **Data Preview:** Displays query results in a structured tabular format.
- **CSV Export:** Allows users to download query results for further analysis.
- **Suggested Business Questions:** Helps users explore the dataset through example analytical questions.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Application | Streamlit |
| Database | MySQL |
| AI Integration | Google Gemini API |
| Data Manipulation | Pandas |
| Data Visualization | Plotly |
| Database Connectivity | MySQL Connector |
| Deployment | Streamlit Community Cloud |
| Version Control | Git, GitHub |

## How It Works

1. The user enters a question in natural language.
2. Gemini AI interprets the question and generates an SQL query.
3. The application validates the generated SQL query.
4. The validated query is executed against the MySQL database.
5. Retrieved data is displayed in a table.
6. Plotly generates an interactive visualization when the result supports it.
7. Gemini AI analyzes the results and generates business insights.
8. Users can download the results as a CSV file.

## Project Architecture

**User Input → Gemini API → SQL Query Generation → SQL Validation → MySQL Database → Query Results → Plotly Visualization → AI-Generated Insights**

## Dataset

The application works with a retail sales dataset containing more than 524,000 records.

Key fields include:

- Invoice Number
- Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country
- Revenue

Data preprocessing included checking for missing values and duplicates, handling cancellations and invalid transactions, and calculating revenue using quantity and unit price.

## Example Questions

Users can ask questions such as:

- What is the total revenue generated?
- Which countries generate the highest revenue?
- What are the top 10 best-selling products?
- How does revenue change month over month?
- Which products have the highest sales quantity?
- What is the average order value?
- Which months have the highest sales?

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-analytics-assistant.git
cd ai-analytics-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project directory and add your credentials:

```env
GEMINI_API_KEY=your_gemini_api_key

MYSQL_HOST=your_mysql_host
MYSQL_PORT=your_mysql_port
MYSQL_USER=your_mysql_username
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=ai_analytics
```

Replace the placeholder values with your own credentials.

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Deployment

The application is deployed using Streamlit Community Cloud and connected to the GitHub repository.

The MySQL database is hosted on Railway. Application credentials are configured through Streamlit secrets rather than being stored in the source code.

## Future Enhancements

- Support for additional datasets and database tables.
- Advanced analytical queries and KPI reporting.
- More flexible visualization recommendations.
- Improved SQL validation and query safety.
- Support for additional AI models.

## Author

Developed as a personal project to explore the integration of Generative AI, SQL, and data analytics.

**GitHub:** [My GitHub Profile](https://github.com/Harshita820)

**Live Application:** [AI Analytics Assistant](https://ai-analytics-assistant.streamlit.app/)
