import streamlit as st

st.header("User Profile Generator")
st.subheader("Fill out the form below to generate your profile card")
st.write("This application demonstrates basic Streamlit widgets and event handling.")


with st.form("profile_form"):
    full_name = st.text_input("1. What is your full name?", placeholder="e.g. Ahmad Mizan")

    profession = st.selectbox(
        "2. What is your profession?",
        ["Student", "Designer", "Developer", "Teacher", "Engineer", "Other"]
    )

    age = st.slider("3. Select your age", min_value=1, max_value=100, value=25)

    agree = st.checkbox("Saya berjanji untuk menyimpan info ini")

    submitted = st.form_submit_button("Generate Profile")

if submitted:
    if not full_name.strip():
        st.error("Please enter your full name first.")
    elif not agree:
        st.warning("You need to check the agreement box first.")
    else:
        st.success("Profile generated successfully!")

        

        st.markdown(f"""
        <div style="background-color:#eef2ff; padding:15px; border-radius:10px; margin-bottom:10px;">
            <b>Name:</b> {full_name}
        </div>
        <div style="background-color:#eef2ff; padding:15px; border-radius:10px; margin-bottom:10px;">
            <b>Profession:</b> {profession}
        </div>
        <div style="background-color:#eef2ff; padding:15px; border-radius:10px; margin-bottom:10px;">
            <b>Age:</b> {age}
        </div>
        </div>
        """, unsafe_allow_html=True)

st.image("https://www.python.org/static/img/python-logo.png", caption="Python Logo")
