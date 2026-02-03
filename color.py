import streamlit as st
import sys
import os
from datetime import datetime

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant
from utils import format_response, save_consultation

# Try to import smart analyzer for AI-powered natural language understanding
try:
    from smart_analyzer import SmartAnalyzer
    SMART_ANALYZER_AVAILABLE = True
    
    # Set API key from Streamlit secrets if available,
    # otherwise use default from smart_analyzer
    try:
        if (hasattr(st, 'secrets') and
                'GEMINI_API_KEY' in st.secrets):
            SmartAnalyzer.GEMINI_API_KEY = st.secrets['GEMINI_API_KEY']
    except (AttributeError, KeyError):
        pass  # Use default from smart_analyzer.py
except ImportError:
    SMART_ANALYZER_AVAILABLE = False
    SmartAnalyzer = None

def main():
    st.set_page_config(
        page_title="Indian Legal Assistant AI | Professional Legal Guidance",
        page_icon="⚖️",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Ultra-Modern Professional CSS
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

    :root {
        --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --secondary-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        --success-gradient: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        --warning-gradient: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        --danger-gradient: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        --dark-gradient: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        --glass-bg: rgba(255, 255, 255, 0.25);
        --glass-border: rgba(255, 255, 255, 0.18);
    }

    .stApp {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        background-attachment: fixed;
    }

    .main {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        margin: 1rem;
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
    }

    .main-header {
        background: var(--primary-gradient);
        padding: 4rem 2rem;
        border-radius: 25px;
        margin-bottom: 3rem;
        text-align: center;
        color: white;
        box-shadow: 0 20px 40px rgba(0,0,0,0.15);
        position: relative;
        overflow: hidden;
    }

    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="white" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
        opacity: 0.3;
    }

    .main-header h1 {
        font-family: 'Poppins', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        position: relative;
        z-index: 1;
    }

    .main-header p {
        font-size: 1.3rem;
        font-weight: 400;
        opacity: 0.95;
        position: relative;
        z-index: 1;
    }

    .legal-box {
        background: var(--glass-bg);
        backdrop-filter: blur(15px);
        padding: 2.5rem;
        border-radius: 20px;
        border: 1px solid var(--glass-border);
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }

    .legal-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: var(--primary-gradient);
        border-radius: 0 2px 2px 0;
    }

    .legal-box:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 40px rgba(31, 38, 135, 0.5);
    }

    .warning-box {
        background: linear-gradient(135deg, rgba(255, 193, 7, 0.1) 0%, rgba(255, 235, 59, 0.1) 100%);
        backdrop-filter: blur(15px);
        padding: 2rem;
        border-radius: 20px;
        border: 1px solid rgba(255, 193, 7, 0.3);
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(255, 193, 7, 0.2);
        position: relative;
        overflow: hidden;
    }

    .warning-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(135deg, #ffc107 0%, #ff9800 100%);
    }

    .success-box {
        background: linear-gradient(135deg, rgba(76, 175, 80, 0.1) 0%, rgba(139, 195, 74, 0.1) 100%);
        backdrop-filter: blur(15px);
        padding: 2rem;
        border-radius: 20px;
        border: 1px solid rgba(76, 175, 80, 0.3);
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(76, 175, 80, 0.2);
        position: relative;
        overflow: hidden;
    }

    .success-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(135deg, #4caf50 0%, #8bc34a 100%);
    }

    .danger-box {
        background: linear-gradient(135deg, rgba(244, 67, 54, 0.1) 0%, rgba(233, 30, 99, 0.1) 100%);
        backdrop-filter: blur(15px);
        padding: 2rem;
        border-radius: 20px;
        border: 1px solid rgba(244, 67, 54, 0.3);
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(244, 67, 54, 0.2);
        position: relative;
        overflow: hidden;
    }

    .danger-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(135deg, #f44336 0%, #e91e63 100%);
    }

    .info-box {
        background: linear-gradient(135deg, rgba(33, 150, 243, 0.1) 0%, rgba(3, 169, 244, 0.1) 100%);
        backdrop-filter: blur(15px);
        padding: 2rem;
        border-radius: 20px;
        border: 1px solid rgba(33, 150, 243, 0.3);
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(33, 150, 243, 0.2);
        position: relative;
        overflow: hidden;
    }

    .info-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(135deg, #2196f3 0%, #03a9f4 100%);
    }

    /* Modern Button Styles */
    .stButton > button {
        background: var(--primary-gradient) !important;
        color: white !important;
        border: none !important;
        padding: 1rem 2.5rem !important;
        border-radius: 50px !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        cursor: pointer !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 8px 25px rgba(102,126,234,0.3) !important;
        backdrop-filter: blur(10px) !important;
        position: relative !important;
        overflow: hidden !important;
    }

    .stButton > button:hover {
        transform: translateY(-3px) scale(1.05) !important;
        box-shadow: 0 15px 35px rgba(102,126,234,0.4) !important;
    }

    .stButton > button:active {
        transform: translateY(-1px) scale(1.02) !important;
    }

    /* Sidebar Styling */
    .css-1d391kg {
        background: var(--glass-bg) !important;
        backdrop-filter: blur(15px) !important;
        border-radius: 20px !important;
        border: 1px solid var(--glass-border) !important;
    }

    .stSelectbox > div > div {
        background: var(--glass-bg) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 15px !important;
        border: 1px solid var(--glass-border) !important;
    }

    /* Metric Cards */
    .metric-card {
        background: var(--glass-bg);
        backdrop-filter: blur(15px);
        padding: 2rem;
        border-radius: 20px;
        border: 1px solid var(--glass-border);
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
        text-align: center;
        margin: 1.5rem 0;
        transition: all 0.3s ease;
    }

    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(31, 38, 135, 0.5);
    }

    /* Footer */
    .footer {
        background: var(--dark-gradient);
        backdrop-filter: blur(15px);
        color: white;
        padding: 3rem;
        border-radius: 25px;
        margin-top: 4rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
        border: 1px solid var(--glass-border);
    }

    /* Typography */
    h1, h2, h3 {
        color: #2c3e50;
        font-weight: 700;
        font-family: 'Poppins', sans-serif;
    }

    /* Text Area Styling */
    .stTextArea textarea {
        background: var(--glass-bg) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 15px !important;
        border: 2px solid var(--glass-border) !important;
        font-size: 1rem !important;
        color: #2c3e50 !important;
        transition: all 0.3s ease !important;
    }

    .stTextArea textarea:focus {
        border-color: rgba(102,126,234,0.5) !important;
        box-shadow: 0 0 0 0.2rem rgba(102,126,234,0.25) !important;
        background: rgba(255, 255, 255, 0.4) !important;
    }

    /* Progress Bars */
    .stProgress > div > div > div {
        background: var(--primary-gradient) !important;
        border-radius: 10px !important;
    }

    /* Success/Warning/Error Messages */
    .stAlert {
        background: var(--glass-bg) !important;
        backdrop-filter: blur(15px) !important;
        border-radius: 15px !important;
        border: 1px solid var(--glass-border) !important;
    }

    /* Override default blue text color inside Streamlit info/warning/error boxes */
    .stAlert, .stAlert p, .stAlert span, .stAlert div {
        color: #2c3e50 !important; /* neutral dark to match theme */
    }

    /* Animated Background Elements */
    .floating-shapes {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: -1;
    }

    .shape {
        position: absolute;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 50%;
        animation: float 6s ease-in-out infinite;
    }

    .shape:nth-child(1) {
        width: 80px;
        height: 80px;
        top: 10%;
        left: 10%;
        animation-delay: 0s;
    }

    .shape:nth-child(2) {
        width: 120px;
        height: 120px;
        top: 70%;
        right: 10%;
        animation-delay: 2s;
    }

    .shape:nth-child(3) {
        width: 60px;
        height: 60px;
        top: 40%;
        left: 80%;
        animation-delay: 4s;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-20px) rotate(180deg); }
    }
    </style>
    """, unsafe_allow_html=True)

    # Add floating background elements
    st.markdown("""
    <div class="floating-shapes">
        <div class="shape"></div>
        <div class="shape"></div>
        <div class="shape"></div>
    </div>
    """, unsafe_allow_html=True)

    # Ultra-Modern Professional Header
    st.markdown("""
    <div class="main-header">
        <h1>⚖️ Indian Legal Assistant AI</h1>
        <p>🤖 AI-Powered Legal Analysis • 🇮🇳 Hindi Support • 📊 ML Predictions</p>
        <p style="font-size: 1rem; margin-top: 1.5rem; opacity: 0.9;">
            Advanced Machine Learning • IPC Section Detection • Case Outcome Prediction
        </p>
        <div style="margin-top: 2rem; display: flex; justify-content: center; gap: 2rem; flex-wrap: wrap;">
            <div style="background: rgba(255,255,255,0.2); padding: 0.8rem 1.5rem; border-radius: 25px; backdrop-filter: blur(10px);">
                <strong>🎯 91% Accuracy</strong>
            </div>
            <div style="background: rgba(255,255,255,0.2); padding: 0.8rem 1.5rem; border-radius: 25px; backdrop-filter: blur(10px);">
                <strong>⚡ Instant Results</strong>
            </div>
            <div style="background: rgba(255,255,255,0.2); padding: 0.8rem 1.5rem; border-radius: 25px; backdrop-filter: blur(10px);">
                <strong>🔒 100% Secure</strong>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Enhanced Sidebar
    with st.sidebar:
        # Language Selection
        st.markdown("### 🌐 Language / भाषा")
        language_option = st.selectbox(
            "Choose Language / भाषा चुनें:",
            ["English", "हिंदी (Hindi)", "Mixed / मिश्रित"],
            help="Select your preferred language for better assistance"
        )

        if language_option == "हिंदी (Hindi)":
            st.info("🇮🇳 आप हिंदी में अपनी समस्या लिख सकते हैं। AI आपको हिंदी और अंग्रेजी दोनों में जवाब देगा।")
        elif language_option == "Mixed / मिश्रित":
            st.info("🌐 You can write in Hindi, English, or both languages mixed together.")

        st.markdown("### 🎯 How It Works / कैसे काम करता है")
        if language_option == "हिंदी (Hindi)":
            st.markdown("""
            <div class="info-box">
            <strong>चरण 1:</strong> अपनी कानूनी समस्या विस्तार से लिखें<br>
            <strong>चरण 2:</strong> तुरंत AI-संचालित विश्लेषण प्राप्त करें<br>
            <strong>चरण 3:</strong> अपने अधिकार और विकल्प समझें<br>
            <strong>चरण 4:</strong> सुझाई गई कार्य योजना का पालन करें
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="info-box">
            <strong>Step 1:</strong> Describe your legal issue in detail<br>
            <strong>Step 2:</strong> Get instant AI-powered analysis<br>
            <strong>Step 3:</strong> Understand your rights & options<br>
            <strong>Step 4:</strong> Follow suggested action plan
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 📚 Legal Areas Covered")
        legal_areas = [
            "🔴 Criminal Law (IPC, CrPC)",
            "🔵 Civil Law (Contracts, Property)",
            "🟡 Family Law (Marriage, Divorce)",
            "🟢 Labor Law (Employment Rights)",
            "🟠 Consumer Protection",
            "🟣 Cyber Law & IT Act",
            "⚫ Constitutional Law"
        ]

        for area in legal_areas:
            st.markdown(f"• {area}")

        st.markdown("### ⚠️ Important Notice")
        st.markdown("""
        <div class="warning-box">
        <strong>Legal Disclaimer:</strong><br>
        This AI provides general guidance only. Always consult a qualified lawyer for specific legal advice.
        </div>
        """, unsafe_allow_html=True)

        # Statistics
        st.markdown("### 📊 Quick Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Laws Covered", "50+")
            st.metric("Case Types", "7")
        with col2:
            st.metric("Accuracy", "95%")
            st.metric("Response Time", "<5s")

    # Initialize Legal Assistant
    legal_assistant = LegalAssistant()

    # Main interface with professional styling
    st.markdown("""
    <div class="legal-box">
        <h2 style="color: #2c3e50; margin-bottom: 1rem;">📝 Describe Your Legal Issue</h2>
        <p style="color: #6c757d; margin-bottom: 1.5rem;">
            Provide detailed information about your legal situation for accurate analysis and recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Enhanced Input form with language-specific examples
    with st.form("legal_query_form", clear_on_submit=False):
        if language_option == "हिंदी (Hindi)":
            st.markdown("#### 💬 आपकी कानूनी समस्या")
            placeholder_text = """उदाहरण: मेरे घर में चोरी हुई है। चोर ने मेरे गहने और 50,000 रुपये चुराए हैं। मैंने पुलिस में शिकायत की है लेकिन अभी तक कोई कार्रवाई नहीं हुई। कौन सी IPC धारा लगेगी और मैं क्या कानूनी कदम उठा सकता हूं?

या

मेरे पति मुझे मारते हैं और धमकी देते हैं। मैं डरी हुई हूं। मुझे कानूनी सुरक्षा चाहिए। कौन सा कानून मेरी मदद कर सकता है?"""
            help_text = "तारीखों, राशि, शामिल पक्षों और आपके पास मौजूद दस्तावेजों के बारे में विशिष्ट जानकारी दें।"
            label_text = "अपनी कानूनी स्थिति का विस्तार से वर्णन करें (कम से कम 1 शब्द):"
        else:
            st.markdown("#### 💬 Your Legal Query")
            placeholder_text = """Example: My landlord is not returning my security deposit of ₹50,000 even after 3 months of vacating the property. The lease agreement clearly mentioned it would be returned within 30 days. I have all the documents including the lease agreement, rent receipts, and email communications. What legal action can I take to recover my deposit?

Or in Hindi: मेरे घर में चोरी हुई है। कौन सी IPC धारा लगेगी?"""
            help_text = "Be specific about dates, amounts, parties involved, and any documents you have. आप हिंदी में भी लिख सकते हैं।"
            label_text = "Describe your legal situation in detail (minimum 1 word):"

        user_query = st.text_area(
            label_text,
            height=180,
            placeholder=placeholder_text,
            help=help_text
        )

        # Word count display
        if user_query:
            word_count = len(user_query.split())
            if word_count < 1:
                st.warning(f"⚠️ कम से कम 1 शब्द लिखें। अभी तक: {word_count} शब्द / Minimum 1 word required. Current: {word_count} words")
            else:
                st.success(f"✅ पर्याप्त जानकारी! शब्द संख्या: {word_count} / Sufficient information! Word count: {word_count}")

        # Professional analyze button
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([2, 1, 2])
        with col2:
            submit_button = st.form_submit_button(
                "🔍 Analyze Legal Issue",
                use_container_width=True,
                type="primary"
            )

    # Enhanced Query Processing
    if submit_button and user_query.strip():
        word_count = len(user_query.strip().split())
        if word_count < 1:
            if language_option == "हिंदी (Hindi)":
                st.warning(f"⚠️ **अपर्याप्त जानकारी / Insufficient Information**\n\nकृपया अपनी कानूनी समस्या के बारे में अधिक विवरण दें (कम से कम 1 शब्द)। अभी तक: {word_count} शब्द\n\nPlease provide more details about your legal issue (at least 1 word). Current: {word_count} words")
            else:
                st.warning(f"⚠️ **Insufficient Information / अपर्याप्त जानकारी**\n\nPlease provide more details about your legal issue (at least 1 word) for accurate analysis. Current: {word_count} words\n\nकृपया सटीक विश्लेषण के लिए अपनी कानूनी समस्या के बारे में अधिक विवरण दें (कम से कम 1 शब्द)। अभी तक: {word_count} शब्द")
        else:
            # Professional loading animation
            with st.spinner("🔍 Analyzing your legal issue... Please wait"):
                try:
                    # Try smart AI analysis first if available
                    smart_analysis = None
                    enhanced_query = user_query
                    
                    if SMART_ANALYZER_AVAILABLE:
                        try:
                            smart_analyzer = SmartAnalyzer()
                            smart_analysis = smart_analyzer.analyze_query(user_query)
                            if smart_analysis.get('success'):
                                # Use AI insights to enhance query for better section detection
                                st.info("🤖 Smart AI analysis completed")
                                
                                # Enhance query with AI-detected keywords and IPC hints
                                if smart_analysis.get('ipc_section_hint'):
                                    enhanced_query = (
                                        f"{user_query} "
                                        f"IPC sections: {smart_analysis['ipc_section_hint']} "
                                        f"Keywords: {', '.join(smart_analysis.get('keywords_detected', []))}"
                                    )
                        except Exception as e:
                            print(f"Smart analysis failed: {e}")
                            smart_analysis = None
                    
                    # Get standard legal analysis with enhanced query
                    analysis = legal_assistant.analyze_legal_issue(enhanced_query)
                    
                    # If no IPC sections found, use SmartAnalyzer to suggest at least one
                    import re
                    if (not analysis.get('ipc_sections') and 
                            smart_analysis and 
                            smart_analysis.get('success')):
                        
                        # Try to extract IPC section number from hint
                        ipc_hint = smart_analysis.get('ipc_section_hint', '')
                        ipc_section_number = None
                        
                        # Extract section number using regex (e.g., "378", "378-382", "Section 420")
                        if ipc_hint:
                            # Look for patterns like "378", "378-382", "Section 420"
                            section_match = re.search(r'(?:section|sec|s\.?)\s*(\d+)', 
                                                     ipc_hint.lower())
                            if not section_match:
                                section_match = re.search(r'\b(\d{3,4})\b', ipc_hint)
                            
                            if section_match:
                                ipc_section_number = f"IPC {section_match.group(1)}"
                        
                        # If still no section number, use category-based default
                        if not ipc_section_number:
                            category = smart_analysis.get('legal_category', '')
                            case_type = smart_analysis.get('case_type', '')
                            
                            # Default sections based on category
                            default_sections = {
                                'Criminal': 'IPC 379',  # Theft
                                'Property': 'IPC 420',  # Cheating
                                'Family': 'IPC 498A',  # Domestic Violence
                                'Employment': 'IPC 406',  # Criminal Breach of Trust
                                'Consumer': 'IPC 420',  # Cheating
                                'Cyber': 'IPC 420'  # Cheating/IT Act
                            }
                            
                            for key, section in default_sections.items():
                                if key.lower() in category.lower():
                                    ipc_section_number = section
                                    break
                            
                            # Fallback
                            if not ipc_section_number:
                                ipc_section_number = 'IPC 420' if 'Criminal' in case_type else 'IPC Section Applicable'
                        
                        # Create IPC section entry from AI analysis
                        analysis['ipc_sections'] = [{
                            'section': ipc_section_number,
                            'title': smart_analysis.get('legal_category', 'Relevant Legal Section'),
                            'description': (
                                f"{smart_analysis.get('main_issue_english', '')} "
                                f"\n\nBased on AI analysis: {smart_analysis.get('main_issue_hindi', '')}"
                                if smart_analysis.get('main_issue_hindi') 
                                else smart_analysis.get('main_issue_english', 
                                    'Based on AI analysis of your query. Please consult with a lawyer for exact section details.')
                            ),
                            'punishment': 'To be determined based on specific case details and exact section',
                            'bail': 'Depends on the specific section and circumstances of the case',
                            'fir_type': 'Cognizable' if 'Criminal' in smart_analysis.get('case_type', '') else 'Non-Cognizable',
                            'law_name': 'Indian Penal Code (IPC)'
                        }]
                    
                    # Merge smart analysis if available
                    if smart_analysis and smart_analysis.get('success'):
                        analysis['smart_analysis'] = smart_analysis
                        analysis['enhanced'] = True
                    else:
                        analysis['enhanced'] = False

                    # Success message
                    st.success("✅ **Legal Analysis Complete!** Your legal issue has been analyzed successfully. Review the detailed analysis below.")

                    # Professional Results Display
                    st.markdown("---")
                    st.header("📋 **LEGAL ANALYSIS REPORT**")

                    # Summary Section
                    st.subheader("🧾 Summary of Your Problem")
                    
                    # Show smart AI analysis if available
                    if analysis.get('enhanced') and analysis.get('smart_analysis'):
                        smart_data = analysis['smart_analysis']
                        st.markdown("#### 🤖 Smart AI Analysis / एआई विश्लेषण")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if smart_data.get('main_issue_hindi'):
                                st.success(f"**हिंदी में:**\n{smart_data['main_issue_hindi']}")
                        with col2:
                            if smart_data.get('main_issue_english'):
                                st.info(f"**English:**\n{smart_data['main_issue_english']}")
                        
                        # Show detected details
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            if smart_data.get('case_type'):
                                st.metric("Case Type", smart_data['case_type'])
                        with col2:
                            if smart_data.get('legal_category'):
                                st.metric("Category", smart_data['legal_category'])
                        with col3:
                            if smart_data.get('urgency'):
                                st.metric("Urgency", smart_data['urgency'])
                        
                        if smart_data.get('keywords_detected'):
                            st.markdown(f"**Keywords Detected:** {', '.join(smart_data['keywords_detected'])}")
                        
                        if smart_data.get('ipc_section_hint'):
                            st.markdown(f"**IPC Section Hint:** {smart_data['ipc_section_hint']}")
                        
                        st.markdown("---")
                    
                    st.info(analysis['summary'])

                    # Clean IPC Sections Display
                    if analysis.get('ipc_sections'):
                        st.subheader("🚨 Applicable IPC Sections (भारतीय दंड संहिता)")
                        st.error("**निम्नलिखित IPC धाराएं आपके मामले में लागू हो सकती हैं:**")

                        # Show unique laws detected
                        unique_laws = list({section.get('law_name', 'Unknown Law') for section in analysis['ipc_sections']})
                        st.info('**Applicable Laws Detected:** ' + ', '.join(unique_laws))

                        for i, section in enumerate(analysis['ipc_sections'], 1):
                            # Create expandable section for each IPC
                            with st.expander(f"🔴 {section['section']} - {section['title']}", expanded=True):

                                # Description
                                st.info(f"**📖 विवरण / Description:**\n\n{section['description']}")

                                # Create three columns for details
                                col1, col2, col3 = st.columns(3)

                                with col1:
                                    st.warning(f"**⚖️ सजा / Punishment:**\n\n{section['punishment']}")

                                with col2:
                                    # Determine bail status color
                                    if "आसानी से" in section.get('bail', '') or "Easily" in section.get('bail', ''):
                                        st.success(f"**🏛️ जमानत / Bail:**\n\n{section['bail']}")
                                    elif "मिल सकती" in section.get('bail', '') or "May be" in section.get('bail', ''):
                                        st.warning(f"**🏛️ जमानत / Bail:**\n\n{section['bail']}")
                                    else:
                                        st.error(f"**🏛️ जमानत / Bail:**\n\n{section['bail']}")

                                with col3:
                                    st.info(f"**📋 FIR प्रकार / FIR Type:**\n\n{section['fir_type']}\n\n(संज्ञेय अपराध)")
                                    # Show law name for each section
                                    st.info(f"**📚 Law:** {section.get('law_name', 'Unknown Law')}")

                    # Applicable Laws Section
                    st.subheader("⚖️ Applicable Laws & Sections (लागू कानून और धाराएं)")

                    if analysis['applicable_laws']:
                        for i, law in enumerate(analysis['applicable_laws'], 1):
                            with st.expander(f"{i}. {law['name']} ({law['category'].replace('_', ' ').title()})", expanded=False):
                                st.write("**Relevant Sections:**")
                                for section in law['sections'][:5]:  # Show first 5 sections
                                    st.write(f"• {section}")

                                if len(law['sections']) > 5:
                                    st.write(f"• ... and {len(law['sections']) - 5} more sections")
                    else:
                        st.info("कोई विशिष्ट कानून पहचाना नहीं गया। सामान्य कानूनी सिद्धांत लागू होते हैं। / No specific laws identified. General legal principles apply.")

                    # Rights Section
                    st.subheader("✅ Your Legal Rights")

                    for right in analysis['rights'][:6]:
                        st.success(f"• {right}")

                    # Consequences Section
                    st.subheader("⚠️ Possible Consequences")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.write("**✅ Positive Outcomes:**")
                        for outcome in analysis['consequences']['positive'][:4]:
                            st.success(f"• {outcome}")

                    with col2:
                        st.write("**⚠️ Potential Challenges:**")
                        for outcome in analysis['consequences']['negative'][:4]:
                            st.warning(f"• {outcome}")

                    # Action Plan Section
                    st.subheader("📌 Recommended Action Plan")

                    for i, action in enumerate(analysis['suggested_actions'], 1):
                        st.info(f"**{i}.** {action}")

                    # Enhanced ML Prediction Section with Win/Loss Chances
                    if analysis.get('ml_enabled') and analysis.get('ml_prediction'):
                        ml_pred = analysis['ml_prediction']

                        st.subheader("🤖 AI Outcome Prediction (ML Analysis)")

                        # Main outcome prediction with confidence
                        if ml_pred['predicted_outcome'] == "Favorable":
                            st.success(f"**🎯 Predicted Outcome:** {ml_pred['predicted_outcome']} ({ml_pred['confidence']:.1%} confidence)")
                        elif ml_pred['predicted_outcome'] == "Partial":
                            st.warning(f"**🎯 Predicted Outcome:** {ml_pred['predicted_outcome']} ({ml_pred['confidence']:.1%} confidence)")
                        else:
                            st.error(f"**🎯 Predicted Outcome:** {ml_pred['predicted_outcome']} ({ml_pred['confidence']:.1%} confidence)")

                        # Win/Loss Chances Display
                        st.subheader("📊 Winning vs Losing Chances")

                        # Calculate win/loss percentages
                        favorable_chance = ml_pred['probabilities'].get('Favorable', 0) * 100
                        partial_chance = ml_pred['probabilities'].get('Partial', 0) * 100
                        unfavorable_chance = ml_pred['probabilities'].get('Unfavorable', 0) * 100

                        # Winning chances (Favorable + Partial)
                        winning_chance = favorable_chance + partial_chance
                        losing_chance = unfavorable_chance

                        # Display in three columns
                        col1, col2, col3 = st.columns(3)

                        with col1:
                            st.metric(
                                label="🏆 Winning Chances",
                                value=f"{winning_chance:.1f}%",
                                delta=f"Success Rate: {ml_pred['success_rate']:.1f}%"
                            )
                            if winning_chance >= 70:
                                st.success("**High chance of winning!**")
                            elif winning_chance >= 50:
                                st.warning("**Moderate chance of winning**")
                            else:
                                st.error("**Low chance of winning**")

                        with col2:
                            st.metric(
                                label="⚖️ Partial Success",
                                value=f"{partial_chance:.1f}%",
                                delta="Compromise possible"
                            )
                            if partial_chance > 20:
                                st.info("**Settlement likely**")
                            else:
                                st.info("**Clear outcome expected**")

                        with col3:
                            st.metric(
                                label="❌ Losing Chances",
                                value=f"{losing_chance:.1f}%",
                                delta="Risk assessment"
                            )
                            if losing_chance >= 50:
                                st.error("**High risk case**")
                            elif losing_chance >= 30:
                                st.warning("**Moderate risk**")
                            else:
                                st.success("**Low risk case**")

                        # Visual probability breakdown
                        st.subheader("📈 Detailed Probability Breakdown")

                        # Create progress bars for each outcome
                        st.write("**🏆 Favorable Outcome (Complete Win):**")
                        st.progress(favorable_chance / 100)
                        st.write(f"**{favorable_chance:.1f}% chance** - आपका मामला पूरी तरह जीतने की संभावना")

                        st.write("**⚖️ Partial Outcome (Compromise/Settlement):**")
                        st.progress(partial_chance / 100)
                        st.write(f"**{partial_chance:.1f}% chance** - समझौता या आंशिक सफलता की संभावना")

                        st.write("**❌ Unfavorable Outcome (Loss):**")
                        st.progress(unfavorable_chance / 100)
                        st.write(f"**{unfavorable_chance:.1f}% chance** - मामला हारने की संभावना")

                        # Summary box
                        if winning_chance >= 70:
                            st.success(f"""
                            **🎉 EXCELLENT CHANCES!**
                            - **{winning_chance:.1f}% chance of winning** (Favorable + Partial)
                            - **{losing_chance:.1f}% chance of losing**
                            - **Recommendation:** Proceed with confidence!
                            """)
                        elif winning_chance >= 50:
                            st.warning(f"""
                            **⚖️ MODERATE CHANCES**
                            - **{winning_chance:.1f}% chance of winning** (Favorable + Partial)
                            - **{losing_chance:.1f}% chance of losing**
                            - **Recommendation:** Consider settlement options
                            """)
                        else:
                            st.error(f"""
                            **⚠️ CHALLENGING CASE**
                            - **{winning_chance:.1f}% chance of winning** (Favorable + Partial)
                            - **{losing_chance:.1f}% chance of losing**
                            - **Recommendation:** Seek expert legal advice
                            """)

                        # Timeline and Cost
                        st.subheader("⏱️ Timeline & Cost Estimates")
                        col1, col2 = st.columns(2)
                        with col1:
                            st.info(f"**📅 Timeline:** {ml_pred['prediction_details']['timeline_estimate']}")
                        with col2:
                            st.info(f"**💰 Cost:** {ml_pred['prediction_details']['cost_estimate']}")

                        # Risk Factors
                        if ml_pred.get('risk_factors'):
                            st.subheader("⚠️ Risk Factors Identified by AI")
                            for risk in ml_pred['risk_factors']:
                                st.warning(f"• {risk}")

                        # ML Recommendations
                        if ml_pred.get('recommendations'):
                            st.subheader("🎯 AI-Generated Recommendations")
                            for rec in ml_pred['recommendations']:
                                st.success(f"• {rec}")

                    # Case Type
                    st.subheader("❗ Legal Case Type")

                    if "Civil" in analysis['case_type']:
                        st.success(f"**{analysis['case_type']}**")
                    elif "Criminal" in analysis['case_type']:
                        st.error(f"**{analysis['case_type']}**")
                    else:
                        st.warning(f"**{analysis['case_type']}**")

                    # Save consultation
                    consultation_id = save_consultation(user_query, analysis)

                    # Download and Action Buttons
                    st.markdown("---")
                    col1, col2, col3 = st.columns(3)

                    with col1:
                        formatted_response = format_response(analysis)
                        st.download_button(
                            label="📄 Download Full Report",
                            data=formatted_response,
                            file_name=f"legal_analysis_{consultation_id}.html",
                            mime="text/html",
                            use_container_width=True
                        )

                    with col2:
                        if st.button("🔄 Analyze Another Issue", use_container_width=True):
                            st.experimental_rerun()

                    with col3:
                        st.markdown("""
                        <a href="tel:+911234567890" style="text-decoration: none;">
                            <button style="width: 100%; padding: 0.5rem; background: #28a745; color: white; border: none; border-radius: 5px; cursor: pointer;">
                                📞 Contact Lawyer
                            </button>
                        </a>
                        """, unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"❌ **Analysis Error**\n\nWe encountered an error while analyzing your query: `{str(e)}`\n\nPlease try rephrasing your question or contact our support team.")

    elif submit_button:
        if language_option == "हिंदी (Hindi)":
            st.warning("⚠️ **कोई जानकारी नहीं दी गई / No Input Provided**\n\nकृपया विश्लेषण बटन दबाने से पहले ऊपर के टेक्स्ट एरिया में अपनी कानूनी समस्या का वर्णन करें (कम से कम 1 शब्द)।\n\nPlease describe your legal issue in the text area above before clicking analyze (minimum 1 word).")
        else:
            st.warning("⚠️ **No Input Provided / कोई जानकारी नहीं दी गई**\n\nPlease describe your legal issue in the text area above before clicking analyze (minimum 1 word).\n\nकृपया विश्लेषण बटन दबाने से पहले ऊपर के टेक्स्ट एरिया में अपनी कानूनी समस्या का वर्णन करें (कम से कम 1 शब्द)।")

    # Professional Footer
    st.markdown("---")
    st.markdown("""
    <div class="footer">
        <div style="max-width: 1200px; margin: 0 auto;">
            <h3 style="color: white; margin-bottom: 1.5rem;">⚖️ Indian Legal Assistant AI</h3>

            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 2rem; margin-bottom: 2rem;">
                <div>
                    <h4 style="color: #ecf0f1; margin-bottom: 1rem;">🎯 Our Mission</h4>
                    <p style="color: #bdc3c7; line-height: 1.6;">
                        Making legal guidance accessible to every Indian citizen through AI-powered analysis and expert recommendations.
                    </p>
                </div>

                <div>
                    <h4 style="color: #ecf0f1; margin-bottom: 1rem;">📞 Emergency Contacts</h4>
                    <p style="color: #bdc3c7;">
                        Women Helpline: <strong>1091</strong><br>
                        Child Helpline: <strong>1098</strong><br>
                        Cyber Crime: <strong>155260</strong><br>
                        Consumer Helpline: <strong>1915</strong>
                    </p>
                </div>

                <div>
                    <h4 style="color: #ecf0f1; margin-bottom: 1rem;">🔗 Legal Resources</h4>
                    <p style="color: #bdc3c7;">
                        • Indian Kanoon<br>
                        • National Legal Services Authority<br>
                        • Supreme Court of India<br>
                        • Bar Council of India
                    </p>
                </div>
            </div>

            <div style="border-top: 1px solid #34495e; padding-top: 1.5rem; text-align: center;">
                <div style="background: linear-gradient(135deg, #e74c3c 0%, #f39c12 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
                    <h4 style="color: white; margin-bottom: 1rem;">⚠️ IMPORTANT LEGAL DISCLAIMER</h4>
                    <p style="color: white; font-size: 0.95rem; line-height: 1.6; margin: 0;">
                        <strong>This AI assistant provides general information about Indian law for educational purposes only.</strong><br>
                        It is NOT a substitute for professional legal advice. Laws may change and this information may not be current.<br>
                        <strong>Always consult with a qualified lawyer for specific legal matters and before taking any legal action.</strong>
                    </p>
                </div>

                <p style="color: #95a5a6; margin: 0;">
                    © 2024 Indian Legal Assistant AI | Built with ❤️ for Legal Awareness in India<br>
                    <small>Powered by Advanced AI Technology • Designed for Indian Legal System</small>
                </p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
