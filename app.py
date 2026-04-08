import streamlit as st

st.set_page_config(page_title="Ultimate Expense Tracker", layout="wide")

st.title(" Ultimate Expense Tracker")
st.markdown("An enhanced receipt processing and tracking App.")
import pandas as pd
from PIL import Image

from ocr_engine import OCRProcessor
from expense_manager import ExpenseManager
from database import DatabaseManager

ocr = OCRProcessor(api_key="K82768690088957")
manager = ExpenseManager()
db = DatabaseManager()
st.sidebar.header("Options")

if st.sidebar.button("Clear All Data"):
    db.clear()
    st.sidebar.success("Database cleared!")
uploaded_file = st.file_uploader("Upload Receipt", type=["jpg","png","jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Receipt", width=300) 

if st.button("Process Receipt"):
    with st.spinner("Processing..."):
        text = ocr.extract_text(uploaded_file)

        if text == "":
            st.error("Could not read text. Try clearer image.")   

else:
    amount = manager.extract_amount(text)
    category = manager.categorize(text)
    vendor = manager.extract_vendor(text)
    date = manager.extract_date(text)
db.insert(vendor, amount, category)

st.success("Expense Recorded")

col1, col2, col3 = st.columns(3)
col1.metric("Vendor", vendor)
col2.metric("Amount", f"₦{amount}")
col3.metric("Category", category)

st.write(f"Date: {date}")
st.markdown("---")
st.markdown("---")
st.subheader("Smart Expense Dashboard")

data = db.fetch_all()

if data:
    df = pd.DataFrame(data, columns=["ID","Vendor","Amount","Category"])
    st.dataframe(df, use_container_width=True)

total_spent = df["Amount"].sum()

st.markdown("###  Total Spending")
st.progress(min(total_spent / 50000, 1.0))
st.metric("Total Spent", f"₦{total_spent}")

st.markdown("### Spending by Category")
summary = df.groupby("Category")["Amount"].sum()
st.bar_chart(summary)

top_category = summary.idxmax()
top_amount = summary.max()

st.markdown("###  Insight")
st.success(f"You spend the most on **{top_category}** (₦{top_amount})")

st.markdown("###  Financial Check")
income = st.number_input("Enter your monthly income (₦)", min_value=0.0)

if income > 0:
    savings = income - total_spent

    st.metric("Remaining Balance", f"₦{savings}")

    if savings > 0:
        st.success(" You are spending wisely! even in this Tinubu economy.")
    elif savings == 0:
        st.warning(" You broke even. Be careful!")
    else:
        st.error(" You are overspending! Consider budgeting.")

percent_spent = (total_spent / income) * 100

st.markdown(f"###  You spent {percent_spent:.1f}% of your income")

if percent_spent > 80:
    st.error(" Danger: You are spending too much of your income!")
elif percent_spent > 50:
    st.warning(" Moderate spending — try to save more.")
else:
    st.success(" Great job managing your money!")


    st.info("No data yet.")

data = db.fetch_all()

if data:
    df = pd.DataFrame(data, columns=["ID","Vendor","Amount","Category"])
    st.dataframe(df, use_container_width=True)

    summary = df.groupby("Category")["Amount"].sum()
    st.bar_chart(summary)
else:
    st.info("No data yet.")