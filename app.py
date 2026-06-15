import streamlit as st

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="NayePankh AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🌱 NayePankh Foundation")

st.sidebar.info("""
AI Assistant for:

• Volunteers

• Interns

• Donors

• Awareness Campaigns
""")

st.sidebar.success("AI Internship Project")

# ---------------- HEADER ---------------- #

st.title("🤖 NayePankh AI Assistant")

st.markdown("""
Welcome to the AI-powered assistant designed for NayePankh Foundation.

This system helps users learn about:

- Volunteering
- Internships
- Donations
- Education Programs
- NGO Activities
""")

st.markdown("---")

# ---------------- NGO METRICS ---------------- #

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Volunteers", "500+")

with col2:
    st.metric("Campaigns", "100+")

with col3:
    st.metric("Beneficiaries", "1000+")

st.markdown("---")

# ---------------- VOLUNTEER RECOMMENDATION ---------------- #

st.subheader("🎯 Volunteer Interest Recommendation")

interest = st.selectbox(
    "Choose Your Area of Interest",
    [
        "Education",
        "Fundraising",
        "Content Creation",
        "Social Media",
        "Community Outreach"
    ]
)

if st.button("Get Recommendation"):

    recommendations = {
        "Education":
            "You can participate in teaching programs, mentoring students, and educational workshops.",

        "Fundraising":
            "You can support donation drives and fundraising campaigns.",

        "Content Creation":
            "You can help create blogs, posters, videos, and awareness materials.",

        "Social Media":
            "You can manage social media campaigns and increase outreach.",

        "Community Outreach":
            "You can engage directly with communities and support field activities."
    }

    st.success(recommendations[interest])

st.markdown("---")

# ---------------- CHATBOT MEMORY ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- CHAT INPUT ---------------- #

prompt = st.chat_input("Ask anything about NayePankh Foundation...")

if prompt:

    # Save user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    user_question = prompt.lower()

    # ---------------- RESPONSE LOGIC ---------------- #

    if "volunteer" in user_question:

        answer = """
### Volunteer Opportunities

Volunteers can participate in:

- Teaching
- Fundraising
- Awareness Campaigns
- Content Creation
- Community Outreach

We welcome individuals who want to create social impact.
"""

    elif "donation" in user_question:

        answer = """
### Donations

Donations help support:

- Education initiatives
- Community welfare programs
- Awareness campaigns
- Student support activities

Every contribution helps create positive change.
"""

    elif "internship" in user_question:

        answer = """
### Internship Opportunities

NayePankh Foundation provides internship opportunities for students interested in:

- Social Impact
- NGO Operations
- Content Creation
- Campaign Management
- Community Development

Internships help students gain practical experience while contributing to meaningful causes.
"""

    elif "education" in user_question:

        answer = """
### Education Initiatives

NayePankh Foundation supports:

- Student learning programs
- Educational workshops
- Awareness sessions
- Skill development initiatives

The goal is to make education accessible and impactful.
"""

    elif "campaign" in user_question:

        answer = """
### Awareness Campaigns

NayePankh conducts campaigns focused on:

- Social Awareness
- Community Development
- Education
- Public Engagement

Campaigns help spread knowledge and encourage participation.
"""

    else:

        answer = """
### About NayePankh Foundation

NayePankh Foundation is a social organization working in:

- Education
- Volunteering
- Community Welfare
- Awareness Campaigns
- Fundraising Activities

You can ask me about volunteering, internships, donations, education programs, or campaigns.
"""

    # Display assistant message

    with st.chat_message("assistant"):
        st.markdown(answer)

    # Save assistant message

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )