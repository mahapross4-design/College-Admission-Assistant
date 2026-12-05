import streamlit as st

# College data
colleges = {
    "Anna University": {"courses": ["CSE", "ECE", "Mechanical"], "cutoff": 170, "fees": "Rs. 50,000 / year"},
    "SRM University": {"courses": ["CSE", "AI", "ECE"], "cutoff": 150, "fees": "Rs. 2,50,000 / year"},
    "VIT Vellore": {"courses": ["CSE", "IT", "Mechanical"], "cutoff": 160, "fees": "Rs. 2,00,000 / year"},
    "PSG College": {"courses": ["CSE", "ECE", "EEE"], "cutoff": 180, "fees": "Rs. 80,000 / year"},
}

st.set_page_config(page_title="College Admission Assistant")
st.title("🎓 College Admission Assistant")
st.write("Ask about colleges, check your eligibility, and get admission steps.")

menu = st.sidebar.selectbox("Choose", ["Find College", "Check Eligibility", "Admission Steps"])

if menu == "Find College":
    search = st.text_input("Enter college name or course (example: CSE)")
    if search:
        found = False
        for name, data in colleges.items():
            if search.lower() in name.lower() or any(search.lower() in c.lower() for c in data["courses"]):
                st.success(f"**{name}**")
                st.write(f"Courses: {', '.join(data['courses'])}")
                st.write(f"Expected Cutoff: {data['cutoff']}")
                st.write(f"Fees: {data['fees']}")
                found = True
        if not found:
            st.warning("No college found. Try CSE, ECE, Anna University")

elif menu == "Check Eligibility":
    marks = st.number_input("Enter your 12th Cutoff (out of 200)", 0, 200, 150)
    if st.button("Check"):
        st.write("You are eligible for:")
        for name, data in colleges.items():
            if marks >= data["cutoff"]:
                st.write(f"✅ {name} - Cutoff {data['cutoff']}")
        if marks < 150:
            st.info("Try for private colleges or management quota. Don't worry!")

else:
    st.header("Admission Steps")
    st.write("1. Choose course and college")
    st.write("2. Apply online / through counselling")
    st.write("3. Documents needed: 10th, 12th Marksheet, TC, Community Certificate, Aadhar")
    st.write("4. Pay fees and confirm seat")
