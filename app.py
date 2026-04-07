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