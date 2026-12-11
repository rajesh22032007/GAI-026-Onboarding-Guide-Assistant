
import streamlit as st
from onboarding import generate_checklist

st.set_page_config(page_title="Onboarding Guide Assistant", page_icon="📋")
st.title("📋 Onboarding Guide Assistant")
st.write("Generate a role-specific onboarding checklist using the sample company policy.")

role = st.selectbox("Select employee role", ["Software Developer", "HR Executive", "Marketing Executive"])
department = st.text_input("Department", value="Technology")
joining_date = st.date_input("Joining date")

if st.button("Generate checklist"):
    if not department.strip():
        st.warning("Department cannot be empty.")
        st.stop()
    result = generate_checklist(role, department, str(joining_date))
    st.subheader("Your onboarding checklist")
    st.write(f"**Role:** {result['role']}")
    st.write(f"**Department:** {result['department']}")
    st.write(f"**Joining date:** {result['joining_date']}")
    for item in result["checklist"]:
        st.checkbox(item)
    st.caption("Prototype note: this version uses a deterministic local mock generator, not a live AI model.")
