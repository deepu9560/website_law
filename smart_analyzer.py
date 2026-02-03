"""
Smart AI Analyzer for Hindi/Hinglish Legal Queries
Uses Google Gemini API for better understanding
"""

import os
import json
from typing import Dict, Optional

# Set your Gemini API key
GEMINI_API_KEY = "AIzaSyAsijDJ0lGVqM-TxYS29tIapO1NhEyfF8s"

class SmartAnalyzer:
    """Smart analyzer for Hindi/Hinglish queries"""
    
    def __init__(self):
        self.api_key = GEMINI_API_KEY
        
    def analyze_query(self, query: str) -> Dict:
        """
        Analyze query using Gemini API
        Returns structured information about the case
        """
        try:
            import google.generativeai as genai
            
            # Configure Gemini
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel('gemini-pro')
            
            # Create smart prompt
            prompt = f"""आप एक भारतीय कानूनी सहायक हैं। निम्नलिखित JSON format में जवाब दें:

{{
    "case_type": "Civil या Criminal या Mixed",
    "legal_category": "Property/Family/Employment/Consumer/Cyber/Criminal/General",
    "keywords_detected": ["keyword1", "keyword2"],
    "main_issue_hindi": "मुख्य समस्या का संक्षिप्त विवरण हिंदी में",
    "main_issue_english": "Brief description in English",
    "applicable_laws": ["Law 1", "Law 2"],
    "urgency": "Low/Medium/High",
    "ipc_section_hint": "If criminal, which IPC section range (e.g., 378-382)"
}}

User Query: {query}

Important: सिर्फ JSON ही return करें, कोई extra text नहीं।"""
            
            response = model.generate_content(prompt)
            result_text = response.text.strip()
            
            # Clean markdown if present
            if result_text.startswith("```json"):
                result_text = result_text[7:-3]
            elif result_text.startswith("```"):
                result_text = result_text[3:-3]
            
            # Parse JSON
            analysis = json.loads(result_text)
            analysis['success'] = True
            
            return analysis
            
        except ImportError:
            return {
                "success": False,
                "error": "google-generativeai not installed",
                "message": "pip install google-generativeai"
            }
        except json.JSONDecodeError:
            return {
                "success": False,
                "error": "Invalid JSON response",
                "message": "AI response parsing failed"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Analysis failed: {str(e)}"
            }
    
    def is_available(self) -> bool:
        """Check if smart analysis is available"""
        try:
            import google.generativeai
            return True
        except ImportError:
            return False

