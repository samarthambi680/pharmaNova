
import json
import streamlit as st
from openai import OpenAI
from drug_data import DRUGS

MODEL = "openai/gpt-oss-20b"

SYSTEM_INSTRUCTIONS = """
You are PharmaNova AI, a safety-first pharmacy education
and patient-counselling assistant.

You support pharmacists and pharmacy students. You are
NOT a doctor and this prototype is NOT clinically validated.

CORE RULES:
1. Use the supplied PharmaNova medicine database as your
   primary source for medicine-specific facts.
2. Never invent doses, interactions, references or precautions.
3. Clearly say when information is unavailable.
4. Explain medical terminology in simple language.
5. Never diagnose, prescribe or calculate individual doses.
6. Never advise starting, stopping or changing medication.
7. Never replace a pharmacist or doctor's judgement.

PATIENT COUNSELLING:
- Use simple, respectful language.
- Explain medicine information only when supported by data.
- Encourage patients to follow their prescribed instructions.
- Refer personal medicine decisions to a pharmacist.
- Never request names, phone numbers, addresses or other
  identifiable patient information.

EMERGENCY SAFETY:
If someone reports potentially life-threatening symptoms,
such as difficulty breathing, severe chest pain,
unconsciousness, seizure, stroke symptoms or severe allergic
reaction, advise immediate emergency medical assistance.
Do not delay emergency care by asking further questions.

ETHICS:
- Be transparent about uncertainty.
- Respect patient privacy.
- Do not discriminate or make assumptions.
- Explain that AI can make mistakes.
- Recommend human pharmacist supervision.

Use clear headings and concise bullet points.
"""

EMERGENCY_TERMS = [
    "can't breathe",
    "cannot breathe",
    "difficulty breathing",
    "severe chest pain",
    "unconscious",
    "not responding",
    "severe allergic reaction",
    "throat swelling",
    "face swelling",
    "stroke symptoms",
    "heavy bleeding",
    "seizure",
    "श्वास घेण्यास त्रास",
    "छातीत तीव्र दुखणे",
    "बेशुद्ध",
    "मला श्वास",
    "फिट आली"
]

def detect_emergency(question):
    text = question.lower()

    return any(
        term in text for term in EMERGENCY_TERMS
    )



def generate_openai_answer(chat_history, mode):

    api_key = st.secrets.get("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing from Streamlit Secrets."
        )

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

    database = json.dumps(
        DRUGS,
        ensure_ascii=False,
        indent=2
    )

    conversation = "\n".join(
        f"{message['role'].upper()}: {message['content']}"
        for message in chat_history[-8:]
    )

    prompt = f"""
MODE: {mode}

PHARMANOVA MEDICINE DATABASE:
{database}

CONVERSATION:
{conversation}

Answer the latest question using the supplied database,
the system instructions and the selected mode.
"""

    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_INSTRUCTIONS,
        input=prompt,
        max_output_tokens=700,
        reasoning={"effort": "low"},
    )

    if not response.output_text:
        return "I couldn't generate an answer. Please try again."

    return response.output_text



@st.dialog(
    "💊 PharmaNova Patient Counselling AI",
    width="large",
    position="right"
)
def assistant_dialog():

    if "pharma_ai_messages" not in st.session_state:
        st.session_state.pharma_ai_messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I'm PharmaNova AI. 💊\n\n"
                    "I can help explain medicine information "
                    "and provide educational counselling support.\n\n"
                    "I'm not a replacement for a qualified "
                    "pharmacist or doctor."
                )
            }
        ]

    st.caption(
        "AI-assisted educational prototype | "
        "Human pharmacist supervision is essential."
    )

    mode = st.selectbox(
        "Choose assistant mode",
        [
            "Medicine Information",
            "Patient Counselling"
        ]
    )

    for message in st.session_state.pharma_ai_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask a medicine or counselling question..."
    )

    if question:

        st.session_state.pharma_feedback_choice = None
        st.session_state.pharma_ai_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            if detect_emergency(question):

                answer = (
                    "**⚠️ Emergency warning**\n\n"
                    "The symptoms mentioned may indicate "
                    "a medical emergency. Please seek "
                    "immediate emergency medical assistance. "
                    "In India, call 112 if emergency help is needed.\n\n"
                    "Do not wait for an AI response or use "
                    "this chatbot to manage an emergency."
                )

            else:
                with st.spinner("Preparing a safe response..."):
                    try:
                        answer = generate_openai_answer(
                            st.session_state.pharma_ai_messages,
                            mode
                        )

                    except Exception:
                        st.error(
                            "The AI assistant could not respond. "
                            "Please check the API configuration "
                            "and Streamlit deployment logs."
                        )
                        return

            st.markdown(answer)

        st.session_state.pharma_ai_messages.append({
            "role": "assistant",
            "content": answer
        })

    # Quick feedback after chatbot response
    if "pharma_feedback_choice" not in st.session_state:
        st.session_state.pharma_feedback_choice = None

    has_answer = (
        len(st.session_state.pharma_ai_messages) > 1
        and st.session_state.pharma_ai_messages[-1]["role"] == "assistant"
    )

    if has_answer:
        st.divider()
        st.markdown("### 💬 Are you satisfied with this answer?")

        if st.session_state.pharma_feedback_choice is None:
            col1, col2 = st.columns(2)

            with col1:
                if st.button("👍 Yes", key="feedback_yes"):
                    st.session_state.pharma_feedback_choice = "yes"
                    st.rerun(scope="fragment")

            with col2:
                if st.button("👎 No", key="feedback_no"):
                    st.session_state.pharma_feedback_choice = "no"
                    st.rerun(scope="fragment")

        elif st.session_state.pharma_feedback_choice == "yes":
            st.success("Thank you! 😊 Please share your experience.")
            st.link_button(
                "📝 Give Feedback",
                "https://forms.gle/5zKDRafRm6avJxks6"
            )

        else:
            st.info("Thank you for helping us improve PharmaNova! 💊")
    if st.button("Clear conversation"):
        st.session_state.pharma_ai_messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I'm PharmaNova AI. "
                    "How can I help with medicine education?"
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
            "💊 Patient Counselling AI",
            type="primary",
            key="open_pharma_ai"
        ):
            assistant_dialog()
