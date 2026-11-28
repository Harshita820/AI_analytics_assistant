import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px
import os
import re
from google import genai
from dotenv import load_dotenv

load_dotenv()

def get_config(key):
    try:
        return st.secrets[key]
    except(KeyError, FileNotFoundError):
        return os.getenv(key)        

client = genai.Client(api_key=get_config("GEMINI_API_KEY"))

schema_description = """
    MySQL table: retail_sales
    
    Columns:
    - InvoiceNo: invoice identifier
    - StockCode: product identifier
    - Description: product description
    - Quantity: quantity sold
    - InvoiceDate: transaction date and time
    - UnitPrice: unit price in pounds sterling
    - CustomerID: customer identifier, may be missing
    - Country: customer country
    - Revenue: Quantity * UnitPrice for retained positive-sales
      transactions. Cancelled invoices and non-positive quantities
      or prices were excluded during data preparation.
    
    Use Revenue for the project's defined positive-sales metric.
    """

def generate_sql(question):
   
    prompt = f"""
    You are a SQL analyst working with MySQL.
    
    Use only the following schema:
    {schema_description}
    
    User question: {question}
    
    Return one MySQL SELECT query only.
    Do not use markdown fences.
    Do not modify any data.
    """
    
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text.strip()

def explain_results(question, results_df):

    if results_df.empty:
        return "No results found for this question."

    prompt = f"""
    You are an experienced business data analyst.

    User question:
    {question}

    SQL query results:
    {results_df.to_string(index=False)}

    Explain these results in simple language.

     Analyze the results and provide:

    1. **Key Finding:** Explain the most important result.
    2. **Data Observations:** Highlight important patterns,
       comparisons or trends visible in the results.
    3. **Business Implications:** Explain what these findings
       could mean for the business.
    4. **Recommendation:** Suggest one practical action
       based on the available data.

    Important instructions:
    - Use simple, professional language.
    - Include actual numbers from the results.
    - Do not invent statistics or facts.
    - Do not make assumptions beyond the available data.
    - Keep the explanation concise and easy to understand.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text

def get_db_connection():
    
    return mysql.connector.connect(
        host = get_config("MYSQL_HOST"),
        port = int(get_config("MYSQL_PORT") or 3306),
        user = get_config("MYSQL_USER"),
        password = get_config("MYSQL_PASSWORD"),
        database = get_config("MYSQL_DATABASE"),
        connection_timeout = 30
    )

def validate_sql(sql):

    # 1. Check if SQL is empty
    if not isinstance(sql, str) or not sql.strip():
        raise ValueError("SQL is empty.")
 
    sql = sql.strip()

    # 2. Remove Markdown code formatting
    sql = re.sub(r"```sql|```", "", sql, flags=re.IGNORECASE).strip()

    # 3. Reject comments and multiple queries
    if any(x in sql for x in ["--", "/*", "*/", "#"]):
        raise ValueError("SQL comments are not allowed.")

    sql = sql.rstrip(";").strip()

    if ";" in sql:
        raise ValueError("Only one SQL query is allowed.")

    # 4. Allow only SELECT queries
    if not re.match(r"^SELECT\b", sql, re.IGNORECASE):
        raise ValueError("Only SELECT queries are allowed.")

    # 5. Block dangerous SQL commands
    blocked = [
        "INSERT", "UPDATE", "DELETE", "DROP", "ALTER",
        "CREATE", "TRUNCATE", "REPLACE", "GRANT", "REVOKE",
        "CALL", "LOAD_FILE", "INTO OUTFILE", "INTO DUMPFILE",
        "FOR UPDATE", "SLEEP", "BENCHMARK"
    ]

    for word in blocked:
        if re.search(r"\b" + word + r"\b", sql, re.IGNORECASE):
            raise ValueError(f"Blocked SQL operation: {word}")

    # 6. Allow only retail_sales table
    tables = re.findall(
        r"\b(?:FROM|JOIN)\s+(\w+)", sql, re.IGNORECASE
    )

    if not tables or any(t.lower() != "retail_sales" for t in tables):
        raise ValueError("Only retail_sales table is allowed.")

    # 7. Add default limit
    if not re.search(r"\bLIMIT\b", sql, re.IGNORECASE):
        sql += " LIMIT 100"

    return sql


def run_query(sql):

    safe_sql = validate_sql(sql)

    connection = get_db_connection()

    try:
        cursor = connection.cursor()
        
        try:
            
            cursor.execute(safe_sql)
    
            columns = [column[0] for column in cursor.description]
    
            rows = cursor.fetchall()
    
            results_df = pd.DataFrame(rows, columns = columns)
    
            return results_df

        finally:
            
            cursor.close()

    finally: 

        connection.close()





def create_chart(results_df):

    if results_df.empty or len(results_df.columns) < 2:
        st.info("Not enough data to generate a chart.")
        return

    df = results_df.copy()

    # Convert numerical columns into numeric format
    for col in df.columns:
        converted = pd.to_numeric(df[col], errors="coerce")

        # Convert only if all existing values are numeric
        if converted.notna().sum() == df[col].notna().sum():
            df[col] = converted

    # Identify numerical and categorical columns
    numeric_columns = df.select_dtypes(include="number").columns
    category_columns = df.select_dtypes(exclude="number").columns

    if len(numeric_columns) == 0 or len(category_columns) == 0:
        st.info("No suitable columns found for visualization.")
        return

    x_column = category_columns[0]
    y_column = numeric_columns[0]

    # Generate bar chart
    fig = px.bar(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} by {x_column}",
        text=y_column
    )

    fig.update_layout(
        xaxis_title=x_column,
        yaxis_title=y_column,
        template="plotly_white"
    )

    fig.update_xaxes(
    tickmode="array",
    tickvals=df[x_column].tolist(),
    tickangle=-45
    )

    st.plotly_chart(fig, use_container_width=True)

# Streamlit page configuration

st.set_page_config(
    page_title="AI Analytics Assistant",
    page_icon="📊",
    layout="wide"
)



# Custom CSS styling

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

h1 {
    color: #1e293b;
    font-weight: 700;
}

h2, h3 {
    color: #334155;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 8px 20px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

.stTextInput input {
    border-radius: 8px;
}

[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# Application title

st.title("📊 AI Analytics Assistant")

st.markdown(
      """
    Explore your retail sales data using natural language.
    Generate SQL queries, visualize results and discover
    meaningful business insights with AI.
    """
)

st.divider()

# User question input

question = st.text_input(
    "Enter your business question",
    placeholder="e.g. Which 5 countries generate the highest revenue?"
)

# Ask button

if st.button("Generate Insights"):

    if question:

        try:
            # Generate SQL
            with st.spinner("Generating SQL..."):
                generated_sql = generate_sql(question)

            # Display generated SQL
            st.subheader("Generated SQL")
            st.code(generated_sql, language="sql")

            # Execute SQL
            with st.spinner("Executing SQL..."):
                results_df = run_query(generated_sql)

            # Display results
            st.subheader("Query Results")
            st.dataframe(results_df, use_container_width=True)

            csv = results_df.to_csv(index = False).encode("utf-8")
            st.download_button(
                label = "Download results as CSV",
                data = csv,
                file_name = "query_results.csv",
                mime = "text/csv",
                on_click = "ignore")

            #Data Visualization
            st.subheader("Data Visualization")
            create_chart(results_df)

            # Generate explanation
            with st.spinner("Analyzing results..."):
                explanation = explain_results(
                    question,
                    results_df
                )

            st.subheader("AI Insights")
            st.write(explanation)

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter a question.")





