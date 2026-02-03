# 🏛️ Indian Legal Assistant AI

A comprehensive AI-powered legal guidance system specifically designed for Indian law. This application provides instant legal analysis, identifies relevant laws and sections, explains user rights, and suggests actionable steps for various legal issues.

## 🌟 Features

### Core Functionality
- **Instant Legal Analysis**: Get immediate analysis of your legal issues
- **Law Identification**: Automatically identifies relevant Indian laws and sections
- **Rights Explanation**: Clear explanation of your legal rights
- **Action Guidance**: Step-by-step suggestions for next steps
- **Case Classification**: Determines if your case is civil, criminal, or mixed
- **Machine Learning Predictions**: ML-based case outcome predictions and success rate analysis
- **Hindi Language Support**: Comprehensive Hindi query understanding

### Supported Legal Areas
- **Criminal Law**: IPC, CrPC, domestic violence, cyber crimes
- **Civil Law**: Contracts, property disputes, torts
- **Family Law**: Marriage, divorce, custody, inheritance
- **Labor Law**: Employment disputes, wage issues, termination
- **Consumer Law**: Product defects, service issues, consumer rights
- **Property Law**: Real estate, rent disputes, property transfer
- **Constitutional Law**: Fundamental rights, writ petitions

### User Interface
- **Clean Design**: Modern, professional interface
- **Mobile Responsive**: Works on all devices
- **Easy Navigation**: Intuitive user experience
- **Download Reports**: Save analysis as HTML files
- **Consultation History**: Track previous consultations

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd indian-legal-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run main.py
   ```

4. **Open in browser**
   - The app will automatically open in your default browser
   - If not, go to `http://localhost:8501`

## 📖 How to Use

### Step 1: Describe Your Issue
Enter a detailed description of your legal problem in the text area. Be specific about:
- What happened?
- When did it happen?
- Who are the parties involved?
- What documents do you have?

### Step 2: Get Analysis
Click "🔍 Analyze" to get instant legal guidance including:
- Summary of your problem
- Applicable laws and sections
- Your legal rights
- Possible outcomes
- Suggested actions
- Case type classification

### Step 3: Take Action
Follow the suggested steps provided in the analysis. Remember to consult a qualified lawyer for specific legal advice.

## 🏗️ Project Structure

```
indian-legal-assistant/
├── main.py                 # Main Streamlit application
├── legal_assistant.py      # Core legal analysis logic
├── legal_database.py       # Database of Indian laws
├── config.py              # Configuration and constants
├── utils.py               # Utility functions
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── consultations/        # Saved consultation records
```

## 🔧 Configuration

### Adding New Laws
To add new laws or sections, edit `legal_database.py`:

```python
'new_category': {
    'Law Name': {
        'description': 'Description of the law',
        'keywords': ['keyword1', 'keyword2'],
        'relevant_sections': ['Section 1', 'Section 2']
    }
}
```

### Customizing Keywords
Modify `config.py` to add new legal keywords:

```python
LEGAL_KEYWORDS = {
    'new_category': ['keyword1', 'keyword2', 'keyword3']
}
```

## 📊 Example Queries

### Property Dispute
*"My landlord is not returning my security deposit of ₹50,000 even after 3 months of vacating the property. The lease agreement mentioned it would be returned within 30 days. What legal action can I take?"*

### Employment Issue
*"I was terminated from my job without any notice period or severance pay. I had been working for 2 years. Is this legal? What are my rights?"*

### Consumer Complaint
*"I bought a smartphone that stopped working after 15 days. The company is refusing to replace it despite valid warranty. How can I get my money back?"*

### Family Matter
*"My spouse is not paying maintenance amount as ordered by the court. What steps can I take to enforce the court order?"*

## ⚖️ Legal Disclaimer

**IMPORTANT**: This AI assistant provides general information about Indian law for educational purposes only. It is NOT a substitute for professional legal advice. 

- Always consult with a qualified lawyer for specific legal matters
- Laws may change and this information may not be current
- Each case is unique and requires individual assessment
- The AI may not have access to the latest legal updates

## 🛠️ Technical Details

### Built With
- **Streamlit**: Web application framework
- **Python**: Core programming language
- **HTML/CSS**: Custom styling
- **JSON**: Data storage for consultations

### Key Components

1. **LegalAssistant Class**: Main analysis engine
2. **LegalDatabase Class**: Repository of Indian laws
3. **Utility Functions**: Formatting and data handling
4. **Configuration**: Keywords and legal mappings

### Data Flow
1. User enters query → 
2. Text preprocessing → 
3. Keyword extraction → 
4. Law matching → 
5. Rights identification → 
6. Action suggestions → 
7. Formatted response

## 🔒 Privacy & Security

- **No Personal Data Storage**: Only consultation summaries are saved locally
- **Local Processing**: All analysis happens on your machine
- **No External APIs**: Completely offline operation
- **Data Control**: You control all saved data

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Add New Laws**: Expand the legal database
2. **Improve Analysis**: Enhance the AI logic
3. **Fix Bugs**: Report and fix issues
4. **Documentation**: Improve guides and examples
5. **Testing**: Test with various legal scenarios

## 📞 Support & Resources

### Emergency Helplines
- **Women Helpline**: 1091
- **Child Helpline**: 1098
- **Cyber Crime**: 155260
- **Consumer Helpline**: 1915

### Legal Aid
- **National Legal Services Authority**: https://nalsa.gov.in
- **State Legal Services**: Available in each state
- **District Legal Services**: Available in each district

### Online Legal Resources
- Indian Kanoon (indiankanoon.org)
- Manupatra
- SCC Online
- Bar and Bench
- Live Law

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Indian legal system and judiciary
- Open source community
- Legal professionals who reviewed the content
- Beta testers and feedback providers

---

**Remember**: When in doubt, always consult a qualified lawyer. This tool is meant to guide you, not replace professional legal advice.

For technical support or legal database updates, please create an issue in the repository.
