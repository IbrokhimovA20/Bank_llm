import streamlit as st
import sqlite3
import pandas as pd
from model import generate_sql
from excel import create_excel_report

# Page title
st.title("🏦 Bank AI Yordamchisi")
st.write("Oddiy til bilan savol bering")

# User input
question = st.text_input("Savolingiz:")

# Process button
if st.button("So'rov yuborish"):
    if question:
        # Generate SQL
        sql = generate_sql(question)
        st.write("SQL:")
        st.code(sql)
        
        # Run query
        if not sql.startswith("--"):
            conn = sqlite3.connect("bank.db")
            df = pd.read_sql_query(sql, conn)
            conn.close()
            
            # Show results
            st.write("Natijalar:")
            st.dataframe(df)
            
            # Create Excel
            filename = create_excel_report(df, question)
            
            # Download button
            with open(filename, "rb") as file:
                st.download_button("Excel yuklab olish", file.read(), filename)
        else:
            st.error("SQL yaratib bo'lmadi")
    else:
        st.error("Savol kiriting")