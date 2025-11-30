import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()  # Load .env


# ---------------------------
# LLM Setup
# ---------------------------
def get_llm():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("GROQ_API_KEY not found. Add it in a `.env` file.")
        st.stop()

    return ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=api_key,
        temperature=0.8,
    )


def build_chain():
    # Strong instructions so hashtags ALWAYS come in a separate section
    prompt = ChatPromptTemplate.from_template(
        """
You are a Social Media Content Strategy AI Agent.

User details:
- Brand: {brand}
- Audience: {audience}
- Platform: {platform}
- Tone of voice: {tone}
- Number of post ideas: {num_ideas}

For each idea (from 1 to {num_ideas}), output in **exactly** this format:

Idea #<n>: <Short title>

Post Concept:
<2–3 lines describing the visual idea and message>

Caption:
<1–2 lines caption text. Do NOT include any hashtags here.>

Hashtags:
#tag1 #tag2 #tag3 ...

Important rules:
- Always include a "Hashtags:" line for every idea.
- Never put hashtags in the Caption section.
- Keep everything in clean Markdown.
"""
    )
    return prompt | get_llm()


# ---------------------------
# Format Output – separate sections
# ---------------------------
def format_output(text: str) -> str:
    """
    Make Post Concept, Caption and Hashtags show
    as separate sections with headings.
    Also make lines starting with 'Idea #' big headings.
    """
    # Section headings
    replacements = {
        "**Post Concept:**": "#### Post Concept\n",
        "Post Concept:": "#### Post Concept\n",
        "**Caption:**": "\n\n#### Caption\n",
        "Caption:": "\n\n#### Caption\n",
        "**Hashtags:**": "\n\n#### Hashtags\n",
        "Hashtags:": "\n\n#### Hashtags\n",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)

    # Make "Idea #1: ..." etc into level-3 headings
    lines = []
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("Idea #"):
            line = "### " + stripped  # turn into Markdown h3
        lines.append(line)
    return "\n".join(lines)


# ---------------------------
# Custom Styling (Light Theme)
# ---------------------------
def inject_css():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #dff1ff 0%, #fef9ff 50%, #fff9d6 100%);
            font-family: "Inter", sans-serif;
        }
        .block-container {
            max-width: 950px;
            padding-top: 2rem;
        }
        .title {
            font-size: 2.05rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            color: #111827;
        }
        .subtitle {
            font-size: 1rem;
            color: #4b5563;
            margin-bottom: 1.8rem;
        }
        .card {
            background: rgba(255,255,255,0.92);
            padding: 1.7rem;
            border-radius: 1.25rem;
            border: 1px solid rgba(148,163,184,0.35);
            box-shadow: 0 28px 60px rgba(0,0,0,0.08);
        }
        .section {
            text-transform: uppercase;
            letter-spacing: 0.14em;
            font-size: 0.85rem;
            color: #6b7280;
            font-weight: 700;
            margin: 0.4rem 0;
        }
        .stButton>button {
            background: linear-gradient(135deg, #6366f1, #ec4899);
            border: none;
            color: white;
            padding: 0.7rem 2rem;
            border-radius: 30px;
            font-size: 1.05rem;
            font-weight: 600;
        }
        .stButton>button:hover {
            transform: scale(1.03);
        }
        .output {
            background: white;
            border-radius: 1.25rem;
            padding: 1.6rem;
            margin-top: 1.4rem;
            box-shadow: 0 22px 60px rgba(0,0,0,0.08);
            border: 1px solid rgba(148,163,184,0.35);
        }
        /* BIG headings for "Idea #1", "Idea #2", etc. */
        h3 {
            font-size: 2.1rem !important;
            font-weight: 800 !important;
            color: #111827 !important;
            margin-top: 2.2rem !important;
            margin-bottom: 1rem !important;
            letter-spacing: 0.02em;
        }
        .footer {
            text-align: center;
            margin-top: 2rem;
            font-size: 0.8rem;
            color: #6b7280;
        }
        .footer span {
            font-weight: 700;
            color: #ec4899;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------
# Main UI
# ---------------------------
def main():
    st.set_page_config(page_title="Social Media Agent", page_icon="🤖", layout="centered")
    inject_css()

    st.markdown("<div class='title'>🤖 Social Media Agent</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='subtitle'>Give your brand details — get ready-made content ideas, captions and hashtags.</div>",
        unsafe_allow_html=True,
    )

    # ------- FORM CARD -------
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.markdown("<div class='section'>Step 1 • Brand & Audience</div>", unsafe_allow_html=True)
    brand = st.text_input(
        "Brand Name & Short Description",
        placeholder="Example: LeafCare – organic skincare brand focused on natural ingredients.",
    )
    audience = st.text_area(
        "Target Audience",
        placeholder="Example: Young working professionals interested in eco-friendly products.",
        height=90,
    )

    st.markdown("---")
    st.markdown("<div class='section'>Step 2 • Platform & Tone</div>", unsafe_allow_html=True)

    platform = st.selectbox(
        "Platform",
        ["Instagram", "Facebook", "LinkedIn", "Twitter / X", "TikTok", "YouTube Shorts", "Other"],
    )
    tone = st.selectbox(
        "Tone of Voice",
        [
            "Friendly and conversational",
            "Professional and informative",
            "Bold and energetic",
            "Calm and soothing",
            "Humorous and playful",
        ],
    )
    num_ideas = st.slider("Number of ideas to generate", 1, 10, 3)

    st.markdown("</div>", unsafe_allow_html=True)  # END CARD

    st.write("")  # spacing
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        clicked = st.button("🚀 Generate Content", use_container_width=True)

    if clicked:
        if not brand.strip():
            st.warning("Please enter Brand Name and Description.")
            st.stop()
        if not audience.strip():
            st.warning("Please enter Target Audience.")
            st.stop()

        with st.spinner("Crafting your content..."):
            chain = build_chain()
            raw = chain.invoke(
                {
                    "brand": brand,
                    "audience": audience,
                    "platform": platform,
                    "tone": tone,
                    "num_ideas": num_ideas,
                }
            )
            result = format_output(getattr(raw, "content", str(raw)))

        st.success("Done! Scroll down to read your content.")

        st.markdown("<div class='output'>", unsafe_allow_html=True)
        st.markdown("### ✨ Generated Strategy & Posts")
        st.markdown(result)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='footer'> AI Agent Challenge</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
