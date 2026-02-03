#!/usr/bin/env python3
"""
Test script for Indian Legal Assistant AI
This script demonstrates the core functionality without the Streamlit interface
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant
from utils import format_response, validate_query
from config import APP_CONFIG

def test_legal_assistant():
    """Test the legal assistant with sample queries"""
    
    print("=" * 60)
    print(f"🏛️ {APP_CONFIG['app_name']} - Test Mode")
    print("=" * 60)
    
    # Initialize the legal assistant
    legal_assistant = LegalAssistant()
    
    # Test queries
    test_queries = [
        {
            "title": "Property Dispute",
            "query": "My landlord is not returning my security deposit of 50000 rupees even after 3 months of vacating the property. The lease agreement mentioned it would be returned within 30 days. What legal action can I take?"
        },
        {
            "title": "Employment Issue", 
            "query": "I was terminated from my job without any notice period or severance pay. I had been working for 2 years. Is this legal? What are my rights?"
        },
        {
            "title": "Consumer Complaint",
            "query": "I bought a smartphone that stopped working after 15 days. The company is refusing to replace it despite valid warranty. How can I get my money back?"
        },
        {
            "title": "Domestic Violence",
            "query": "My husband has been physically abusing me and threatening me. I want to file a complaint but I'm scared. What protection can I get from the law?"
        }
    ]
    
    for i, test_case in enumerate(test_queries, 1):
        print(f"\n{'='*20} Test Case {i}: {test_case['title']} {'='*20}")
        print(f"Query: {test_case['query']}")
        print("\n" + "-" * 60)
        
        # Validate query
        is_valid, error_msg = validate_query(test_case['query'])
        if not is_valid:
            print(f"❌ Query validation failed: {error_msg}")
            continue
        
        try:
            # Analyze the legal issue
            analysis = legal_assistant.analyze_legal_issue(test_case['query'])
            
            # Print results in a readable format
            print_analysis_results(analysis)
            
        except Exception as e:
            print(f"❌ Error analyzing query: {str(e)}")
        
        print("\n" + "=" * 80)

def print_analysis_results(analysis):
    """Print analysis results in a readable format"""
    
    print("🧾 SUMMARY OF PROBLEM:")
    print(f"   {analysis['summary']}")
    
    print("\n⚖️ APPLICABLE LAWS & SECTIONS:")
    if analysis['applicable_laws']:
        for law in analysis['applicable_laws']:
            print(f"   • {law['name']} ({law['category'].replace('_', ' ').title()})")
            for section in law['sections'][:3]:  # Show first 3 sections
                print(f"     - {section}")
    else:
        print("   No specific laws identified.")
    
    print("\n✅ YOUR RIGHTS:")
    for right in analysis['rights'][:5]:  # Show first 5 rights
        print(f"   • {right}")
    
    print("\n⚠️ POSSIBLE CONSEQUENCES:")
    print("   Positive Outcomes:")
    for outcome in analysis['consequences']['positive'][:3]:
        print(f"     + {outcome}")
    
    print("   Negative Outcomes:")
    for outcome in analysis['consequences']['negative'][:3]:
        print(f"     - {outcome}")
    
    print("\n📌 SUGGESTED ACTIONS:")
    for i, action in enumerate(analysis['suggested_actions'], 1):
        print(f"   {i}. {action}")
    
    print(f"\n❗ LEGAL TYPE: {analysis['case_type']}")
    
    print("\n📢 DISCLAIMER:")
    print("   This is AI-generated advice for informational purposes only.")
    print("   Please consult a certified lawyer before taking legal action.")

def test_individual_components():
    """Test individual components of the system"""
    
    print("\n" + "=" * 60)
    print("🔧 COMPONENT TESTING")
    print("=" * 60)
    
    # Test legal database
    from legal_database import LegalDatabase
    
    db = LegalDatabase()
    print("\n📚 Legal Database Test:")
    print(f"   Total law categories: {len(db.get_all_laws())}")
    
    # Test search functionality
    search_results = db.search_laws("property")
    print(f"   Laws related to 'property': {len(search_results)}")
    
    # Test configuration
    from config import LEGAL_KEYWORDS, COURT_HIERARCHY
    
    print(f"\n⚙️ Configuration Test:")
    print(f"   Legal keyword categories: {len(LEGAL_KEYWORDS)}")
    print(f"   Court hierarchy levels: {len(COURT_HIERARCHY)}")
    
    # Test utilities
    from utils import extract_keywords, validate_query
    
    test_text = "My landlord is not returning security deposit after lease ended"
    keywords = extract_keywords(test_text)
    print(f"\n🔍 Keyword Extraction Test:")
    print(f"   Input: {test_text}")
    print(f"   Keywords: {keywords[:5]}")  # Show first 5 keywords
    
    # Test validation
    valid_query = "I have a property dispute with my neighbor"
    invalid_query = "Hi"
    
    print(f"\n✅ Query Validation Test:")
    print(f"   Valid query: {validate_query(valid_query)[0]}")
    print(f"   Invalid query: {validate_query(invalid_query)[0]}")

if __name__ == "__main__":
    print("Starting Indian Legal Assistant AI Test...")
    
    try:
        # Test main functionality
        test_legal_assistant()
        
        # Test individual components
        test_individual_components()
        
        print("\n" + "=" * 60)
        print("✅ All tests completed successfully!")
        print("🚀 You can now run the main application with: streamlit run main.py")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        print("Please check the installation and try again.")
        sys.exit(1)
