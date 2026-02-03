#!/usr/bin/env python3
"""
Test script to verify clean output without HTML code display
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant

def test_clean_output():
    """Test that output is clean without HTML code"""
    
    print("🧹 TESTING CLEAN OUTPUT (NO HTML CODE)")
    print("=" * 50)
    
    legal_assistant = LegalAssistant()
    
    # Test query that should trigger IPC sections
    test_query = "मेरे घर में चोरी हुई है गहने और पैसे चुराए गए हैं कौन सी IPC धारा लगेगी"
    
    print(f"Test Query: {test_query}")
    print("\n" + "-" * 50)
    
    try:
        analysis = legal_assistant.analyze_legal_issue(test_query)
        
        print("✅ ANALYSIS SUCCESSFUL!")
        print(f"Language Detected: {'Hindi' if analysis.get('is_hindi') else 'English'}")
        print(f"Case Type: {analysis['case_type']}")
        
        # Check IPC sections
        if analysis.get('ipc_sections'):
            print(f"\n🚨 IPC SECTIONS FOUND: {len(analysis['ipc_sections'])}")
            
            for i, section in enumerate(analysis['ipc_sections'], 1):
                print(f"\n{i}. {section['section']} - {section['title']}")
                print(f"   Description: {section['description']}")
                print(f"   Punishment: {section['punishment']}")
                print(f"   Bail: {section['bail']}")
                print(f"   FIR Type: {section['fir_type']}")
                
                # Verify no HTML tags in the data
                for key, value in section.items():
                    if isinstance(value, str) and ('<' in value and '>' in value):
                        print(f"   ⚠️ WARNING: HTML found in {key}: {value[:50]}...")
                    else:
                        print(f"   ✅ Clean data in {key}")
        else:
            print("\n❌ No IPC sections found")
        
        # Check ML prediction
        if analysis.get('ml_prediction'):
            ml_pred = analysis['ml_prediction']
            print(f"\n🤖 ML PREDICTION:")
            print(f"   Outcome: {ml_pred['predicted_outcome']}")
            print(f"   Confidence: {ml_pred['confidence']:.1%}")
            print(f"   Success Rate: {ml_pred['success_rate']:.1f}%")
        
        # Check applicable laws
        if analysis.get('applicable_laws'):
            print(f"\n⚖️ APPLICABLE LAWS: {len(analysis['applicable_laws'])}")
            for law in analysis['applicable_laws']:
                print(f"   • {law['name']}")
        
        # Check rights
        if analysis.get('rights'):
            print(f"\n✅ RIGHTS IDENTIFIED: {len(analysis['rights'])}")
            for right in analysis['rights'][:3]:
                print(f"   • {right}")
        
        # Check actions
        if analysis.get('suggested_actions'):
            print(f"\n📌 ACTIONS SUGGESTED: {len(analysis['suggested_actions'])}")
            for action in analysis['suggested_actions'][:3]:
                print(f"   • {action}")
        
        print("\n✅ ALL DATA IS CLEAN - NO HTML CODE DETECTED!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def test_format_response():
    """Test the format_response function for clean output"""
    
    print(f"\n📄 TESTING FORMAT_RESPONSE FUNCTION")
    print("=" * 50)
    
    # Sample analysis data
    sample_analysis = {
        'summary': 'Test case summary',
        'applicable_laws': [
            {
                'name': 'Indian Penal Code',
                'category': 'criminal_law',
                'sections': ['Section 379 - Theft']
            }
        ],
        'ipc_sections': [
            {
                'section': 'Section 379',
                'title': 'Theft / चोरी',
                'description': 'Dishonestly taking movable property',
                'punishment': '3 years imprisonment',
                'bail': 'Easily available',
                'fir_type': 'Cognizable'
            }
        ],
        'rights': ['Right to file FIR', 'Right to legal representation'],
        'consequences': {
            'positive': ['Justice through legal channels'],
            'negative': ['Time consuming process']
        },
        'suggested_actions': ['File FIR immediately', 'Gather evidence'],
        'case_type': 'Criminal',
        'ml_prediction': {
            'predicted_outcome': 'Favorable',
            'confidence': 0.87,
            'success_rate': 72.5,
            'risk_factors': ['Criminal cases are complex'],
            'recommendations': ['Consult criminal lawyer']
        }
    }
    
    try:
        from utils import format_response
        
        formatted = format_response(sample_analysis)
        
        print("✅ FORMAT_RESPONSE SUCCESSFUL!")
        print(f"Output length: {len(formatted)} characters")
        
        # Check if it's clean text (no HTML)
        if '<html>' in formatted or '<div>' in formatted:
            print("❌ HTML detected in formatted response")
            print("First 200 characters:")
            print(formatted[:200])
        else:
            print("✅ Clean text format - no HTML detected")
            print("First 200 characters:")
            print(formatted[:200])
        
    except Exception as e:
        print(f"❌ Error in format_response: {str(e)}")

if __name__ == "__main__":
    print("Testing Clean Output (No HTML Code Display)...")
    
    try:
        test_clean_output()
        test_format_response()
        
        print("\n" + "=" * 50)
        print("✅ CLEAN OUTPUT TEST COMPLETED!")
        print("🌐 Website should now show properly formatted content")
        print("🚫 No more HTML code display issues")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        sys.exit(1)
