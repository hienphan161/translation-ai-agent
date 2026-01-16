import streamlit as st
import requests
from typing import Dict

# Page configuration
st.set_page_config(
    page_title="ASEAN Translation",
    page_icon="🌏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .translation-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
    }
    .language-name {
        font-size: 1.3rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .translation-text {
        font-size: 1.1rem;
        line-height: 1.6;
        padding: 0.5rem 0;
    }
    .original-text-box {
        background: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        font-size: 1.1rem;
        padding: 0.75rem;
        border-radius: 8px;
        border: none;
        transition: transform 0.2s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    .success-message {
        padding: 1rem;
        background: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 8px;
        color: #155724;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🌏 ASEAN Translation Service</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Break language barriers across Southeast Asia</p>', unsafe_allow_html=True)

# Sidebar configuration
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    API_URL = st.text_input(
        "API URL",
        value="http://localhost:8000",
        help="URL of the FastAPI translation service"
    )
    
    st.markdown("---")
    st.markdown("### 📖 How to Use")
    st.markdown("""
    1. Make sure the FastAPI server is running:
       ```bash
       uvicorn main:app --reload
       ```
    2. Enter your text in the input field
    3. Click the **Translate** button
    4. View translations in all 8 ASEAN languages
    """)
    
    st.markdown("---")
    st.markdown("### 🌐 Supported Languages")
    languages_list = """
    - 🇮🇩 Indonesian
    - 🇲🇾 Malay
    - 🇹🇭 Thai
    - 🇻🇳 Vietnamese
    - 🇵🇭 Filipino
    - 🇲🇲 Burmese
    - 🇰🇭 Khmer
    - 🇱🇦 Lao
    """
    st.markdown(languages_list)

# Language display names with emojis
LANGUAGE_NAMES = {
    "indonesian": "🇮🇩 Indonesian",
    "malay": "🇲🇾 Malay",
    "thai": "🇹🇭 Thai",
    "vietnamese": "🇻🇳 Vietnamese",
    "filipino": "🇵🇭 Filipino",
    "burmese": "🇲🇲 Burmese",
    "khmer": "🇰🇭 Khmer",
    "lao": "🇱🇦 Lao"
}

# Input section
st.markdown("### ✍️ Enter Text to Translate")
text_input = st.text_area(
    " ",
    placeholder="Type your sentence here... (e.g., 'Hello, how are you?')",
    height=120,
    label_visibility="collapsed"
)

col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    translate_button = st.button("🚀 Translate", type="primary", use_container_width=True)

# Translation results section
if translate_button:
    if not text_input.strip():
        st.error("⚠️ Please enter some text to translate")
    else:
        with st.spinner("🔄 Translating into 8 languages... This may take a moment."):
            try:
                response = requests.post(
                    f"{API_URL}/translate",
                    json={"text": text_input},
                    timeout=30
                )
                response.raise_for_status()
                result = response.json()
                
                # Success message
                st.success("✅ Translation completed successfully!")
                
                # Display original text
                st.markdown("### 📝 Original Text")
                st.markdown(f'<div class="original-text-box"><p style="font-size: 1.2rem; margin: 0;">{result["original_text"]}</p></div>', unsafe_allow_html=True)
                
                # Display translations
                st.markdown("### 🌍 Translations")
                st.markdown("---")
                
                # Create columns for better layout
                col1, col2 = st.columns(2)
                
                translations = result["translations"]
                for idx, (lang_code, translated_text) in enumerate(translations.items()):
                    with col1 if idx % 2 == 0 else col2:
                        language_display = LANGUAGE_NAMES.get(lang_code, lang_code)
                        st.markdown(f"""
                        <div class="translation-card">
                            <div class="language-name">{language_display}</div>
                            <div class="translation-text">{translated_text}</div>
                        </div>
                        """, unsafe_allow_html=True)
                
                # Copy functionality hint
                st.info("💡 Tip: You can copy any translation by selecting the text")
                
            except requests.exceptions.ConnectionError:
                st.error(f"❌ **Connection Error**: Could not connect to API at `{API_URL}`\n\n"
                        "Make sure the FastAPI server is running:\n"
                        "```bash\nuvicorn main:app --reload\n```")
            except requests.exceptions.Timeout:
                st.error("⏱️ **Timeout Error**: Request took too long. Please try again.")
            except requests.exceptions.HTTPError as e:
                error_msg = e.response.text if e.response else str(e)
                st.error(f"🚫 **API Error**: {error_msg}")
            except Exception as e:
                st.error(f"⚠️ **Unexpected Error**: {str(e)}")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666; padding: 2rem;'>"
    "Made with ❤️ for the ASEAN community | Powered by OpenAI GPT-4o"
    "</div>",
    unsafe_allow_html=True
)
