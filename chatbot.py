
import json
import streamlit as st
from google import genai
from google.genai import types
from drug_data import DRUGS


MODEL = "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTIONS = """
You are PharmaNova AI Assistant, an educational pharmacy assistant.

Use ONLY the medicine information supplied in the PharmaNova database.
Do not invent medicine facts, doses, interactions, references or precautions.

Your responsibilities:
- Explain pharmacology in simple, student-friendly language.
- Explain mechanisms, uses, adverse effects and precautions.
- Organise answers with headings and bullet points.
- Mention relevant database references when available.
- Clearly state when the requested information is unavailable.

Safety:
- This is an educational tool, not a clinical decision-making system.
- Do not diagnose or prescribe.
- Do not calculate individual patient doses.
- Do not recommend starting, stopping or changing medicines.
- Refer personal medical questions to a qualified pharmacist or doctor.
- For emergency symptoms, advise immediate medical assessment.
- Never request identifiable patient information.

Be transparent about uncertainty. Never pretend that you verified
information outside the supplied database.
"""


def generate_gemini_answer(chat_history):

    api_key = st.secrets.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing from Streamlit Secrets.")

    client = genai.Client(api_key=api_key)

    database = json.dumps(DRUGS, ensure_ascii=False, indent=2)

    conversation = "\n".join(
        f"{message['role'].upper()}: {message['content']}"
        for message in chat_history[-8:]
    )

    prompt = f"""
PHARMANOVA MEDICINE DATABASE:
{database}

CONVERSATION:
{conversation}

Answer the latest user question using the database and safety rules.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTIONS,
            temperature=0.2,
            max_output_tokens=700
        )
    )

    if not response.text:
        return "I couldn't generate an answer. Please try again."

    return response.text


@st.dialog(
    "🤖 PharmaNova AI Assistant",
    width="large",
    position="right"
)
def assistant_dialog():

    if "pharma_ai_messages" not in st.session_state:
        st.session_state.pharma_ai_messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I'm PharmaNova AI. Ask me about "
                    "medicines in our information library. 💊"
                )
            }
        ]

    st.caption(
        "AI-assisted educational information. "
        "Not a replacement for professional medical advice."
    )

    for message in st.session_state.pharma_ai_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask PharmaNova AI...")

    if question:

        st.session_state.pharma_ai_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    answer = generate_gemini_answer(
                        st.session_state.pharma_ai_messages
                    )
                except Exception as error:
                    st.error(
                        "Gemini couldn't respond. Check your API key, "
                        "model access, quota and deployment logs."
                    )
                    return

            st.markdown(answer)

        st.session_state.pharma_ai_messages.append({
            "role": "assistant",
            "content": answer
        })

        if  st.button("Clear conversation"):
        st.session_state.pharma_ai_messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I'm PharmaNova AI. Ask me about "
                    "medicines in our information library. 💊"
                )
            }
        ]
        st.rerun()


def render_floating_assistant():

    st.markdown(
        """
        <style>
        .st-key-pharmanova_ai_float {
            position: fixed;
            right: 24px;
            bottom: 24px;
            z-index: 9999;
            width: auto;
        }

        .st-key-pharmanova_ai_float button {
            border-radius: 30px;
            padding: 0.65rem 1.1rem;
            box-shadow: 0 4px 14px rgba(0,0,0,0.22);
            font-weight: 600;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    with st.container(key="pharmanova_ai_float"):
        if st.button(
            "🤖 Ask PharmaNova AI",
            type="primary",
            key="open_pharma_ai"
        ):
            assistant_dialog()
