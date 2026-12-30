# Personal Expense & Budget Analyzer

## Project Overview

The Personal Expense & Budget Analyzer is a Python-based application designed to help users manage their daily expenses, track spending patterns, and monitor monthly budgets.

The application uses Streamlit for its user interface, MySQL for data storage, and Power BI for interactive data visualization and analysis.

## Features

- Add new expenses with amount, category, and description.
- View complete expense history.
- Edit and delete existing expenses.
- Set monthly budgets for different categories.
- Track monthly spending against budgets.
- Receive alerts when a category budget is exceeded.
- View total expenses and spending analytics.
- Visualize category-wise and monthly spending trends.
- Explore interactive Power BI dashboards.

## Technologies Used

- Python
- Streamlit
- MySQL
- Power BI
- Pandas
- Plotly

## Project Structure

```text
Expense-Budget-Analyzer/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
```

## Database Setup

Create a MySQL database:

```sql
CREATE DATABASE expense_analyzer;
USE expense_analyzer;
```

Create the expenses table:

```sql
CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    amount DECIMAL(10,2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    expense_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Create the budgets table:

```sql
CREATE TABLE budgets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(50) NOT NULL,
    monthly_limit DECIMAL(10,2) NOT NULL,
    UNIQUE (category)
);
```


4. Make sure your MySQL server is running and the database tables have been created.

5. Run the Streamlit application:

```bash
streamlit run app.py
```

## Power BI Dashboard

The project includes a Power BI dashboard to analyze:

- Total expenses
- Category-wise expense distribution
- Monthly spending trends
- Category spending comparisons
- Budget versus actual spending
- Remaining budget

Open the Power BI report file (`.pbix`) separately in Power BI Desktop.

## Future Enhancements

- User authentication and individual accounts.
- Expense export to Excel and PDF.
- Advanced financial insights.
- Monthly and yearly financial reports.
- Cloud database integration.

##
