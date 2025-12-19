import streamlit as st
import pandas as pd
from supabase import create_client

SUPABASE_URL="https://kgzznzrlqatouuzhmoyb.supabase.co"
SUPABASE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImtnenpuenJscWF0b3V1emhtb3liIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYwNDEzMzEsImV4cCI6MjA4MTYxNzMzMX0.fWsC2q1eSM2AD3xAXf_tMnwASHrURuMMNM5GmK8wU2I"
supabase=create_client(SUPABASE_URL,SUPABASE_KEY)
st.title("HDFC BANK(supabase)")
menu=("REGISTER","VIEW")
choice=st.sidebar.selectbox("Menu",menu)

if choice=="REGISTER":
    name=st.text_input("Enter Name")
    age=st.number_input("AGE",min_value=18)
    account=int(st.number_input("ACCOUNT NUMBER"))
    balance=st.number_input("BALANCE",min_value=1000)
    if st.button("Save"):
        supabase.table("users").insert({
            "name":name,
            "age":age,
            "account":account,
            "balance":balance}).execute()
        st.success("user added successfully")

if choice=="VIEW":
    st.subheader("view users")
    data=supabase.table("users").select("*").execute()
    df=pd.DataFrame(data.data)
    st.dataframe(df)
