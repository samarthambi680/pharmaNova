
import streamlit as st
from drug_data import DRUGS


def find_drug(question):
    question = question.lower()

    for drug in DRUGS:
        names = [
            drug["generic_name"].lower(),
            *[alias.lower() for alias in drug["aliases"]]
        ]

        if any(name in question for name in names):
            return drug

    return None


def render_chatbot_page():

    st.title("🤖 PharmaNova Assistant")

    st.caption(
        "Ask questions about medicines in the PharmaNova library."
    )

    st.info(
        "Educational information only. "
        "Not a substitute for professional medical advice."
    )

    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! Ask me about a medicine available "
                    "in the PharmaNova library."
                )
            }
        ]

    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask about a medicine...")

    if question:

        st.session_state.chat_messages.append(
            {"role": "user", "content": question}
        )

        drug = find_drug(question)

        if drug:
            answer = f"""
**{drug['generic_name']}**

**Class:** {drug['class_name']}

**Mechanism of action:**
{drug['mechanism']}

**Therapeutic uses:**
{chr(10).join('- ' + item for item in drug['therapeutic_uses'])}

**Adverse effects:**
{chr(10).join('- ' + item for item in drug['adverse_effects'])}

**Precautions:**
{chr(10).join('- ' + item for item in drug['precautions'])}

**References:**
{chr(10).join('- [' + ref['title'] + '](' + ref['url'] + ')' for ref in drug['references'])}
"""
        else:
            answer = (
                "I couldn't identify that medicine in my current "
                "database. Please try a medicine name from the "
                "PharmaNova library."
            )

        st.session_state.chat_messages.append(
            {"role": "assistant", "content": answer}
        )

        st.rerun()
