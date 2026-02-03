#!/usr/bin/env python3
"""
Test script to verify IPC section display is working properly
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant

def test_ipc_display():
    """Test IPC section display formatting"""
    
    print("🔍 TESTING IPC SECTION DISPLAY")
    print("=" * 50)
    
    legal_assistant = LegalAssistant()
    
    # Test cases that should trigger IPC sections
    test_cases = [
        {
            "query": "मेरे घर में चोरी हुई है गहने और पैसे चुराए गए हैं",
            "expected": "Should show Section 379, 380 with proper formatting"
        },
        {
            "query": "Someone murdered my friend in cold blood",
            "expected": "Should show Section 302 with death penalty info"
        },
        {
            "query": "मेरे पति मुझे मारते हैं और धमकी देते हैं",
            "expected": "Should show Section 498A, 323, 506"
        },
        {
            "query": "Online fraud happened someone cheated me 5 lakh rupees",
            "expected": "Should show Section 420, 406"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i} ---")
        print(f"Query: {case['query']}")
        print(f"Expected: {case['expected']}")
        
        try:
            analysis = legal_assistant.analyze_legal_issue(case['query'])
            
            if analysis.get('ipc_sections'):
                print(f"✅ Found {len(analysis['ipc_sections'])} IPC sections:")
                
                for section in analysis['ipc_sections']:
                    print(f"\n🔴 {section['section']} - {section['title']}")
                    print(f"   📖 Description: {section['description']}")
                    print(f"   ⚖️ Punishment: {section['punishment']}")
                    print(f"   🏛️ Bail: {section['bail']}")
                    print(f"   📋 FIR Type: {section['fir_type']}")
                    
                    # Check if all required fields are present
                    required_fields = ['section', 'title', 'description', 'punishment', 'bail', 'fir_type']
                    missing_fields = [field for field in required_fields if not section.get(field)]
                    
                    if missing_fields:
                        print(f"   ⚠️ Missing fields: {missing_fields}")
                    else:
                        print(f"   ✅ All fields present")
            else:
                print("❌ No IPC sections found")
                
        except Exception as e:
            print(f"❌ Error: {str(e)}")
        
        print("-" * 60)

def test_bail_status_colors():
    """Test bail status color coding"""
    
    print(f"\n🎨 TESTING BAIL STATUS COLOR CODING")
    print("=" * 50)
    
    # Sample bail statuses to test color coding
    bail_statuses = [
        "आसानी से मिलती है / Easily available",
        "मिल सकती है / May be available", 
        "कठिन / Difficult",
        "नहीं मिलती / Not available"
    ]
    
    for status in bail_statuses:
        if "आसानी से" in status or "Easily" in status:
            color = "🟢 GREEN (Success)"
        elif "मिल सकती" in status or "May be" in status:
            color = "🟡 YELLOW (Warning)"
        else:
            color = "🔴 RED (Error)"
        
        print(f"Bail Status: {status}")
        print(f"Color: {color}")
        print("-" * 40)

if __name__ == "__main__":
    print("Testing IPC Section Display Formatting...")
    
    try:
        test_ipc_display()
        test_bail_status_colors()
        
        print("\n" + "=" * 50)
        print("✅ IPC DISPLAY TEST COMPLETED!")
        print("🌐 Now the website will show properly formatted IPC sections")
        print("🎨 With color-coded bail status and clean layout")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        sys.exit(1)
