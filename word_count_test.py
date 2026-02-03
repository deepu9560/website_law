#!/usr/bin/env python3
"""
Test script to demonstrate 20-word minimum requirement
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils import validate_query

def test_word_count_validation():
    """Test the 20-word minimum requirement"""
    
    print("🔍 WORD COUNT VALIDATION TEST")
    print("=" * 50)
    
    test_queries = [
        {
            "query": "चोरी हुई है",
            "words": 3,
            "expected": False,
            "description": "Too short Hindi query"
        },
        {
            "query": "My house was robbed",
            "words": 4,
            "expected": False,
            "description": "Too short English query"
        },
        {
            "query": "मेरे घर में चोरी हुई है और चोर ने मेरे गहने और पैसे चुराए हैं मैं क्या कानूनी कार्रवाई कर सकता हूं",
            "words": 20,
            "expected": True,
            "description": "Exactly 20 words Hindi query"
        },
        {
            "query": "My landlord is not returning my security deposit of fifty thousand rupees even after three months of vacating the property what should I do",
            "words": 24,
            "expected": True,
            "description": "Valid English query with 24 words"
        },
        {
            "query": "मेरा landlord मेरी security deposit वापस नहीं कर रहा है तीन महीने हो गए हैं मैं क्या legal action ले सकता हूं",
            "words": 21,
            "expected": True,
            "description": "Mixed language query with 21 words"
        }
    ]
    
    for i, test in enumerate(test_queries, 1):
        print(f"\nTest {i}: {test['description']}")
        print(f"Query: {test['query']}")
        print(f"Word Count: {test['words']}")
        
        is_valid, error_msg = validate_query(test['query'])
        
        print(f"Expected: {'Valid' if test['expected'] else 'Invalid'}")
        print(f"Result: {'Valid' if is_valid else 'Invalid'}")
        
        if not is_valid:
            print(f"Error: {error_msg}")
        
        if is_valid == test['expected']:
            print("✅ Test PASSED")
        else:
            print("❌ Test FAILED")
        
        print("-" * 50)

def count_words_demo():
    """Demonstrate word counting for different languages"""
    
    print("\n📊 WORD COUNTING DEMO")
    print("=" * 50)
    
    sample_texts = [
        "चोरी हुई है",  # 3 words
        "मेरे घर में चोरी हुई है",  # 6 words
        "My house was robbed yesterday",  # 5 words
        "मेरा landlord security deposit वापस नहीं कर रहा",  # 8 words
        "मेरे घर में चोरी हुई है और चोर ने मेरे गहने और पैसे चुराए हैं मैं क्या कानूनी कार्रवाई कर सकता हूं",  # 20 words
    ]
    
    for text in sample_texts:
        word_count = len(text.split())
        status = "✅ Valid" if word_count >= 20 else "❌ Too Short"
        print(f"Text: {text}")
        print(f"Words: {word_count} {status}")
        print("-" * 50)

if __name__ == "__main__":
    print("Testing 20-word minimum requirement...")
    
    try:
        test_word_count_validation()
        count_words_demo()
        
        print("\n✅ All word count tests completed!")
        print("🌐 Now the website requires minimum 20 words for analysis")
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        sys.exit(1)
