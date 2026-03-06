import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.title("Physician Difficult Conversation Simulator")

scenario = st.selectbox(
    "Choose Scenario",
    [
        "Disrespectful physician toward nurses",
        "Late rounds delaying discharges",
        "Physician not returning pages"
    ]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Level 1", "Level 2", "Level 3"]
)

if st.button("Start Simulation"):

    prompt = f"""
    You are role-playing a physician colleague.

    Scenario: {scenario}
    Difficulty: {difficulty}

    Respond like a real physician would.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    st.write("Physician:")
    st.write(response.choices[0].message.content)
