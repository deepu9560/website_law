#!/usr/bin/env python3
"""
Demo script to show Hindi language support and IPC section identification
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant
from utils import format_response

def demo_hindi_support():
    """Demonstrate Hindi language support and IPC sections"""
    
    print("🏛️ INDIAN LEGAL ASSISTANT AI - HINDI SUPPORT DEMO")
    print("=" * 70)
    
    # Hindi test queries
    test_queries = [
        {
            "title": "Hindi Query - चोरी का मामला",
            "query": "मेरे घर में चोरी हुई है। चोर ने मेरे गहने और पैसे चुराए हैं। मैं क्या कानूनी कार्रवाई कर सकता हूं? कौन सी IPC धारा लगेगी?"
        },
        {
            "title": "Hindi Query - घरेलू हिंसा",
            "query": "मेरे पति मुझे मारते हैं और धमकी देते हैं। मैं डरी हुई हूं। मुझे कानूनी सुरक्षा चाहिए। कौन सा कानून मेरी मदद कर सकता है?"
        },
        {
            "title": "Mixed Language - Property Issue",
            "query": "मेरा landlord मेरी security deposit वापस नहीं कर रहा। 3 महीने हो गए हैं। Legal action क्या ले सकता हूं?"
        },
        {
            "title": "English Query - Fraud Case",
            "query": "Someone cheated me of 50000 rupees through online fraud. They promised investment returns but disappeared. What IPC sections apply and what should I do?"
        }
    ]
    
    legal_assistant = LegalAssistant()
    
    for i, test_case in enumerate(test_queries, 1):
        print(f"\n{'='*20} Test Case {i}: {test_case['title']} {'='*20}")
        print(f"Query: {test_case['query']}")
        print("\n" + "-" * 70)
        
        try:
            # Analyze the legal issue
            analysis = legal_assistant.analyze_legal_issue(test_case['query'])
            
            # Print results
            print_hindi_analysis_results(analysis)
            
        except Exception as e:
            print(f"❌ Error analyzing query: {str(e)}")
        
        print("\n" + "=" * 80)

def print_hindi_analysis_results(analysis):
    """Print analysis results with Hindi support"""
    
    # Language detection
    is_hindi = analysis.get('is_hindi', False)
    lang_indicator = "🇮🇳 Hindi Detected" if is_hindi else "🇬🇧 English Detected"
    print(f"Language: {lang_indicator}")
    
    print("\n🧾 SUMMARY / सारांश:")
    print(f"   {analysis['summary']}")
    
    # IPC Sections - Highlighted
    if analysis.get('ipc_sections'):
        print("\n🚨 APPLICABLE IPC SECTIONS / लागू IPC धाराएं:")
        for section in analysis['ipc_sections']:
            print(f"   🔴 {section}")
    
    print("\n⚖️ APPLICABLE LAWS / लागू कानून:")
    if analysis['applicable_laws']:
        for law in analysis['applicable_laws']:
            print(f"   • {law['name']} ({law['category'].replace('_', ' ').title()})")
            for section in law['sections'][:3]:
                print(f"     - {section}")
    else:
        print("   No specific laws identified / कोई विशिष्ट कानून पहचाना नहीं गया")
    
    print("\n✅ YOUR RIGHTS / आपके अधिकार:")
    for right in analysis['rights'][:4]:
        print(f"   • {right}")
    
    print("\n⚠️ POSSIBLE CONSEQUENCES / संभावित परिणाम:")
    print("   ✅ POSITIVE / सकारात्मक:")
    for outcome in analysis['consequences']['positive'][:2]:
        print(f"     + {outcome}")
    
    print("   ⚠️ CHALLENGES / चुनौतियां:")
    for outcome in analysis['consequences']['negative'][:2]:
        print(f"     - {outcome}")
    
    print("\n📌 RECOMMENDED ACTIONS / सुझाए गए कदम:")
    for i, action in enumerate(analysis['suggested_actions'][:5], 1):
        print(f"   {i}. {action}")
    
    print(f"\n❗ CASE TYPE / मामले का प्रकार: {analysis['case_type']}")
    
    print("\n📢 DISCLAIMER / अस्वीकरण:")
    if is_hindi:
        print("   यह AI द्वारा उत्पन्न सलाह केवल सूचनात्मक उद्देश्यों के लिए है।")
        print("   कानूनी कार्रवाई से पहले योग्य वकील से सलाह लें।")
    else:
        print("   This is AI-generated advice for informational purposes only.")
        print("   Please consult a certified lawyer before taking legal action.")

def test_ipc_detection():
    """Test IPC section detection specifically"""
    
    print("\n" + "=" * 70)
    print("🔍 IPC SECTION DETECTION TEST")
    print("=" * 70)
    
    ipc_test_cases = [
        "Someone murdered my friend",
        "मेरे साथ बलात्कार हुआ है",
        "Theft happened in my house",
        "चोरी का मामला है",
        "Online fraud and cheating",
        "धोखाधड़ी का केस है",
        "Domestic violence by husband",
        "पति द्वारा घरेलू हिंसा"
    ]
    
    legal_assistant = LegalAssistant()
    
    for query in ipc_test_cases:
        print(f"\nQuery: {query}")
        cleaned_query = legal_assistant._preprocess_query(query)
        ipc_sections = legal_assistant._identify_ipc_sections(cleaned_query)
        
        if ipc_sections:
            print("IPC Sections Identified:")
            for section in ipc_sections:
                print(f"  🔴 {section}")
        else:
            print("  No IPC sections identified")

if __name__ == "__main__":
    print("Starting Hindi Support and IPC Detection Demo...")
    
    try:
        # Test Hindi support
        demo_hindi_support()
        
        # Test IPC detection
        test_ipc_detection()
        
        print("\n" + "=" * 70)
        print("✅ All tests completed successfully!")
        print("🌐 Visit http://localhost:8502 to test the web interface!")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        sys.exit(1)
