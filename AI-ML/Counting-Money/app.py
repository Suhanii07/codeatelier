import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
st.set_page_config(
    page_title="Counting Money - Expense Tracker",
    page_icon="💰",
    layout="wide"
)
conn = sqlite3.connect("expenses.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        amount REAL NOT NULL,
        date TEXT NOT NULL,
        category TEXT NOT NULL
    )
""")

conn.commit()
# Custom Styling
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #FFFFFF !important;
    font-size: 17px;
}

/* Main Headings */
h1, h2, h3 {
    color: #681F32 !important;
}

h1 {
    font-family: Georgia, serif !important;
    font-size: 42px !important;
    font-weight: 700 !important;
    color: #681F32 !important;
}

h2 {
    font-family: Georgia, serif !important;
    font-size: 34px !important;
    font-weight: 700 !important;
    color: #681F32 !important;
}

h3 {
    font-family: Arial, sans-serif !important;
    font-size: 25px !important;
    font-weight: 700 !important;
    color: #681F32 !important;
}
/* Sidebar Background */
[data-testid="stSidebar"] {
    background-color: #F8F3F4 !important;
    border-right: 1px solid #E8DADD;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] p {
    color: #681F32 !important;
}
/* Navigation Layout */
[data-testid="stSidebar"] [role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

/* Navigation Options */
[data-testid="stSidebar"] [role="radiogroup"] label {
    display: flex !important;
    align-items: center !important;
    width: 100% !important;
    min-height: 60px !important;
    box-sizing: border-box !important;
    background: #FFFFFF !important;
    border: 1px solid #E8DADD !important;
    border-radius: 8px !important;
    padding: 12px 18px !important;
    position: relative !important;
    font-size: 17px !important;
    font-style: normal !important;
    font-weight: 500 !important;
}

/* Circle Indicator */
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 16px !important;
    height: 16px !important;
    border: 2px solid #681F32 !important;
    border-radius: 50% !important;
    background: transparent !important;
    margin-right: 12px !important;
}

/* Selected Circle */
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) > div:first-child {
    background: #FFFFFF !important;
    border-color: #FFFFFF !important;
    box-shadow: inset 0 0 0 4px #681F32;
}

/* Selected Option */
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #681F32 !important;
    border-color: #681F32 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) * {
    color: #FFFFFF !important;
}
/* Metric Cards */
[data-testid="stMetric"] {
    background-color: #F8F3F4 !important;
    padding: 25px !important;
    border-radius: 15px !important;
    border: 1px solid #E8DADD !important;
    min-height: 130px;
}

[data-testid="stMetricLabel"] {
    color: #681F32 !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    font-family: Georgia, serif !important;
}

[data-testid="stMetricValue"] {
    color: #681F32 !important;
    font-size: 36px !important;
    font-weight: 700 !important;
    font-family: Georgia, serif !important;
}
/* Transaction History Table */
[data-testid="stDataFrame"] {
    border: 1px solid #E8DADD !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

[data-testid="stDataFrame"] iframe {
    background-color: #F8F3F4 !important;
}
[data-testid="stDataFrame"] {
    background-color: #F8F3F4 !important;
}
</style>
""", unsafe_allow_html=True)


header_col, quote_col = st.columns([2, 1])

with header_col:
    st.title("💰 Counting Money")
    st.caption("Manage your personal finances in one place")

with quote_col:
    st.markdown("""
    <div style="
        font-family: 'Times New Roman', serif;
        color: #681F32;
        font-size: 17px;
        line-height: 1.5;
        text-align: center;
        padding-top: 25px;
    ">
        <div style="display: inline-block; text-align: left;">
            <b>Financial freedom</b> is<br>
            the <i>prettiest</i> thing you<br>
            can wear.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Add Expense", "Transaction History"],
    label_visibility="collapsed"
)

st.sidebar.markdown("""
<div style="position: fixed; bottom: 30px; left: 25px;
            color: #681F32; font-family: Georgia;
            font-style: normal; font-size: 23px;
            line-height: 1.6;">
    Earn.<br>
    Save.<br>
    Invest.<br>
    <b>REPEAT.</b>
</div>
""", unsafe_allow_html=True)
if "expenses" not in st.session_state:
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    st.session_state.expenses = []

    for row in rows:
        st.session_state.expenses.append({
            "Name": row[1],
            "Amount": row[2],
            "Date": row[3],
            "Category": row[4]
        })
if page == "Add Expense":
    st.header("Add a New Expense")

    with st.form("expense_form", clear_on_submit=True):
        expense_name = st.text_input("Expense Name")
        expense_date = st.date_input("Expense Date")
        amount = st.number_input("Amount in ₹", min_value=0.0, step=10.0)
        category = st.selectbox(
            "Category",
            ["Food", "Transport", "Entertainment", "Utilities", "Education", "Others"]
        )
        submitted = st.form_submit_button("Add Expense")

    if submitted:
        if expense_name.strip() == "":
            st.error("Please enter an expense name.")

        elif amount <= 0:
            st.error("Amount must be greater than zero.")

        else:
            new_expense = {
                "Name": expense_name,
                "Amount": amount,
                "Date": expense_date,
                "Category": category
            }

            st.session_state.expenses.append(new_expense)

            cursor.execute(
                """
                INSERT INTO expenses (name, amount, date, category)
                VALUES (?, ?, ?, ?)
                """,
                (
                    expense_name,
                    amount,
                    expense_date.isoformat(),
                    category
                )
            )

            conn.commit()

            st.success("Expense added successfully!")
            
df = pd.DataFrame(st.session_state.expenses)

total_expenses = df["Amount"].sum() if "Amount" in df.columns else 0
# Dashboard section

if page == "Dashboard":
    st.header("Overview")

    # Summary cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Expenses", f"₹{total_expenses}")

    with col2:
        st.metric("Transactions", len(df))

    with col3:
        st.metric(
            "Highest Expense",
            f"₹{df['Amount'].max() if not df.empty else 0}"
        )


    # Prepare two chart columns
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("Spending by Category")

        if not df.empty:
            category_data = df.groupby("Category")["Amount"].sum().reset_index()

            fig = px.pie(
                category_data,
                names="Category",
                values="Amount",
                hole=0.35,
                title="Expenses by Category",
                color_discrete_sequence=[
                    "#681F32", "#8C354D", "#A65B70",
                    "#C27D90", "#D9A6B3", "#E8CDD4"
                ]
            )
            fig.update_traces(
                hovertemplate="Category: %{label}<br>Amount: ₹%{value}<extra></extra>"
            )

            fig.update_layout(
                paper_bgcolor="white",
                plot_bgcolor="white",
                font=dict(color="#681F32"),
                title_font=dict(
                family="Georgia",
                size=19,
                color="#681F32"
)
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("Add some expenses to see your spending chart.")

    with chart_col2:
        st.subheader("Monthly Spending")

        if not df.empty:
            df["Date"] = pd.to_datetime(df["Date"])

            monthly_data = (
                df.groupby(df["Date"].dt.to_period("M"))["Amount"]
                .sum()
                .reset_index()
            )

            monthly_data["Date"] = pd.to_datetime(
            monthly_data["Date"].astype(str)
            ).dt.strftime("%b %Y")

            bar_fig = px.bar(
                monthly_data,
                x="Date",
                y="Amount",
                title="Monthly Expenses",
                color_discrete_sequence=["#681F32"]
            )
            bar_fig.update_traces(
            marker_line_width=0,
            hovertemplate="Month: %{x}<br>Amount: ₹%{y}<extra></extra>"
)

            bar_fig.update_layout(
                paper_bgcolor="white",
                plot_bgcolor="white",
                font=dict(color="#681F32"),
                title_font=dict(
                family="Georgia",
                size=19,
                color="#681F32"),

                xaxis_title="Month",
                yaxis_title="Amount (₹)",
                showlegend=False,
                margin=dict(t=50, b=40, l=40, r=20)
            )

            bar_fig.update_xaxes(
                type="category",
                showline=False,
                showgrid=False
)

            bar_fig.update_yaxes(
                showline=False,
                gridcolor="#F0E1E5"
            )

            st.plotly_chart(bar_fig, use_container_width=True)

        else:
         st.info("Add expenses to see monthly spending.")


if page == "Transaction History":
    st.header("Transaction History")

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Amount": st.column_config.NumberColumn(
                "Amount (₹)",
                format="₹%.2f"
            )
        }
    )


# Footer on every page
st.markdown("""
<style>
.custom-footer {
    position: fixed;
    bottom: 10px;
    right: 25px;
    z-index: 999999;
    font-family: 'Times New Roman', serif;
    font-size: 11px;
    color: #A17B84;
    opacity: 0.9;
    pointer-events: none;
}
</style>

<div class="custom-footer">
    Designed by Suhani
</div>
""", unsafe_allow_html=True)