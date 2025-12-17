import streamlit as st

st.set_page_config(page_title="Tata Capital Loan Assistant")

st.title("🤖 Tata Capital – Personal Loan Assistant")

if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.data = {}

# STEP 0 – Welcome (Master Agent)
if st.session_state.step == 0:
    st.write("Hello! I am your digital loan assistant. I can help you apply for a personal loan.")
    if st.button("Start Loan Application"):
        st.session_state.step = 1

# STEP 1 – Sales Agent
elif st.session_state.step == 1:
    st.subheader("💬 Sales Agent")
    amount = st.number_input("Loan Amount (₹)", min_value=10000, step=10000)
    tenure = st.selectbox("Tenure (Years)", [1, 2, 3, 4, 5])
    salary = st.number_input("Monthly Salary (₹)", min_value=10000, step=5000)

    if st.button("Submit Details"):
        st.session_state.data["amount"] = amount
        st.session_state.data["tenure"] = tenure
        st.session_state.data["salary"] = salary
        st.session_state.step = 2

# STEP 2 – Verification Agent
elif st.session_state.step == 2:
    st.subheader("🪪 Verification Agent")
    name = st.text_input("Full Name")
    phone = st.text_input("Mobile Number")

    if st.button("Verify KYC"):
        st.session_state.data["name"] = name
        st.session_state.data["phone"] = phone
        st.session_state.step = 3

# STEP 3 – Underwriting Agent
elif st.session_state.step == 3:
    st.subheader("📊 Underwriting Agent")

    credit_score = 750  # Mock credit score
    preapproved_limit = 300000

    amount = st.session_state.data["amount"]
    salary = st.session_state.data["salary"]
    emi = amount / (st.session_state.data["tenure"] * 12)

    st.write(f"Credit Score: {credit_score}")
    st.write(f"Pre-approved Limit: ₹{preapproved_limit}")

    if credit_score < 700 or amount > 2 * preapproved_limit:
        decision = "Rejected"
    elif amount <= preapproved_limit:
        decision = "Approved"
    elif emi <= 0.5 * salary:
        decision = "Approved (Salary Verification Required)"
    else:
        decision = "Rejected"

    st.session_state.data["decision"] = decision

    if st.button("View Decision"):
        st.session_state.step = 4

# STEP 4 – Sanction Letter Agent
elif st.session_state.step == 4:
    st.subheader("📄 Sanction Letter")

    decision = st.session_state.data["decision"]

    if "Approved" in decision:
        st.success("Loan Approved ✅")
        st.text(f"""
Dear {st.session_state.data['name']},

We are pleased to inform you that your personal loan request has been approved.

Loan Amount: ₹{st.session_state.data['amount']}
Tenure: {st.session_state.data['tenure']} years
Status: {decision}

Regards,
Tata Capital
        """)
    else:
        st.error("Loan Rejected ❌")
        st.write("Unfortunately, you are not eligible based on the current underwriting criteria.")

    st.button("End Chat")
