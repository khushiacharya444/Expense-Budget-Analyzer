import streamlit as st
import pandas as pd
from database import add_expense, get_expenses, update_expense, delete_expense, set_budget, get_budgets

st.set_page_config(
    page_title="Personal Expense Analyzer",
    page_icon=""
)

st.title("Personal Expense Analyzer")

st.subheader("Add Your Expense")

amount = st.text_input(
    "Enter Amount (₹)",
    placeholder="Type amount here..."
)

category = st.selectbox(
    "Select Category",
    ["Food", "Travel", "Shopping", "Bills", "Other"]
)

description = st.text_input(
    "Expense Description"
)

if st.button("Add Expense"):

    try:
        expense_amount = float(amount)

        if expense_amount <= 0:
            st.error("Amount must be greater than zero.")

        else:
            add_expense(
                expense_amount,
                category,
                description
            )

            st.success("Expense saved in MySQL!")

    except ValueError:
        st.error("Please enter a valid amount.")

    except Exception as e:
        st.error(f"Database error: {e}")

st.divider()
st.subheader("Edit or Delete an Expense")

edit_records = get_expenses()

if edit_records:
    # Create a list of expense IDs and descriptions
    expense_options = {
        f"ID: {row[0]} | {row[2]} | {row[1]} | {row[3]}": row
        for row in edit_records
    }

    selected_expense = st.selectbox(
        "Select an expense",
        list(expense_options.keys())
    )

    selected_row = expense_options[selected_expense]

    expense_id = selected_row[0]
    current_amount = selected_row[1]
    current_category = selected_row[2]
    current_description = selected_row[3]

    with st.form("edit_expense_form"):
        new_amount = st.text_input(
            "Amount",
            value=str(current_amount)
        )

        categories = [
            "Food", "Travel", "Shopping",
            "Bills", "Entertainment", "Other"
        ]

        category_index = (
            categories.index(current_category)
            if current_category in categories else 0
        )

        new_category = st.selectbox(
            "Category",
            categories,
            index=category_index
        )

        new_description = st.text_input(
            "Description",
            value=current_description or ""
        )

        update_button = st.form_submit_button("Update Expense")

        if update_button:
            try:
                amount_value = float(new_amount)

                if amount_value <= 0:
                    st.error("Amount must be greater than zero.")
                else:
                    update_expense(
                        expense_id,
                        amount_value,
                        new_category,
                        new_description
                    )
                    st.success("Expense updated successfully!")
                    st.rerun()

            except ValueError:
                st.error("Please enter a valid amount.")

    if st.button("Delete Selected Expense"):
        delete_expense(expense_id)
        st.success("Expense deleted successfully!")
        st.rerun()

else:
    st.info("No expenses available to edit or delete.")

st.divider()
st.subheader("Monthly Budget Planner")

categories = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Other"
]

with st.form("budget_form"):
    budget_category = st.selectbox(
        "Select Category",
        categories
    )

    budget_amount = st.text_input(
        "Enter Monthly Budget"
    )

    save_budget = st.form_submit_button("Save Budget")

    if save_budget:
        try:
            amount = float(budget_amount)

            if amount <= 0:
                st.error("Budget must be greater than zero.")
            else:
                set_budget(budget_category, amount)
                st.success("Budget saved successfully!")
                st.rerun()

        except ValueError:
            st.error("Please enter a valid budget amount.")


st.subheader("Budget Usage")

budget_records = get_budgets()
expense_records = get_expenses()

if budget_records:
    expense_df = pd.DataFrame(
        expense_records,
        columns=["ID", "Amount", "Category", "Description", "Date"]
    )

    expense_df["Amount"] = pd.to_numeric(expense_df["Amount"])
    expense_df["Date"] = pd.to_datetime(expense_df["Date"])

    current_month = pd.Timestamp.now().to_period("M")

    current_month_df = expense_df[
        expense_df["Date"].dt.to_period("M") == current_month
    ]

    for category, monthly_limit in budget_records:
        spent = current_month_df[
            current_month_df["Category"] == category
        ]["Amount"].sum()

        monthly_limit = float(monthly_limit)
        remaining = monthly_limit - spent

        st.write(f"{category}")
        st.write(f"Budget: {monthly_limit:,.2f}")
        st.write(f"Spent: {spent:,.2f}")

        progress = min(spent / monthly_limit, 1.0)
        st.progress(progress)

        if remaining >= 0:
            st.success(f"Remaining Budget: {remaining:,.2f}")
        else:
            st.error(
                f"Budget exceeded by {abs(remaining):,.2f}"
            )

        st.divider()

else:
    st.info("No budgets set yet. Set your first monthly budget above.")

st.subheader("Expense Analytics Dashboard")

records = get_expenses()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Amount",
            "Category",
            "Description",
            "Date"
        ]
    )

    # Convert date column into datetime format
    df["Date"] = pd.to_datetime(df["Date"])

    # Calculate important values
    total_expenses = df["Amount"].sum()
    total_transactions = len(df)
    highest_expense = df["Amount"].max()

    # Current month expenses
    current_month = pd.Timestamp.now().to_period("M")

    monthly_df = df[
        df["Date"].dt.to_period("M") == current_month
    ]

    monthly_expenses = monthly_df["Amount"].sum()

    # Display summary cards
    col1, col2 = st.columns(2)

    col1.metric(
        "Total Expenses",
        f"₹{total_expenses:,.2f}"
    )

    col2.metric(
        "Total Transactions",
        total_transactions
    )

    col3, col4 = st.columns(2)

    col3.metric(
        "Highest Expense",
        f"₹{highest_expense:,.2f}"
    )

    col4.metric(
        "This Month",
        f"₹{monthly_expenses:,.2f}"
    )

    st.divider()

    # Category-wise analysis
    st.subheader("Category-wise Spending")

    category_data = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    import plotly.express as px

    fig = px.pie(
        category_data,
        names="Category",
        values="Amount",
        title="Expense Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Monthly spending trend
    st.subheader("Monthly Spending Trend")

    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    monthly_data = (
        df.groupby("Month")["Amount"]
        .sum()
        .reset_index()
    )

    fig2 = px.line(
        monthly_data,
        x="Month",
        y="Amount",
        markers=True,
        title="Monthly Expenses"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Expense history
    st.subheader("Complete Expense History")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No expenses available. Add your first expense!")