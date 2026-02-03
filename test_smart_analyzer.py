#!/usr/bin/env python3
"""Quick test for Smart Analyzer"""

from smart_analyzer import SmartAnalyzer

def test():
    print("="*80)
    print("🧪 Testing Smart AI Analyzer")
    print("="*80)
    
    analyzer = SmartAnalyzer()
    
    # Test queries
    test_queries = [
        "मेरे घर में चोरी हुई है। चोर ने मेरे गहने और 50,000 रुपये चुराए हैं।",
        "My landlord is not returning my security deposit. What can I do?",
        "mere husband mujhe maarte hain. main bahut darte hain.",
        "mujhe job se nikala gaya hai bina notice ke"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{'='*80}")
        print(f"Test {i}")
        print(f"{'='*80}")
        print(f"Query: {query}\n")
        
        result = analyzer.analyze_query(query)
        
        if result.get('success'):
            print("✅ Success!")
            print(f"Case Type: {result.get('case_type')}")
            print(f"Category: {result.get('legal_category')}")
            print(f"Urgency: {result.get('urgency')}")
            print(f"Hindi: {result.get('main_issue_hindi')}")
            print(f"English: {result.get('main_issue_english')}")
            if result.get('keywords_detected'):
                print(f"Keywords: {', '.join(result['keywords_detected'])}")
        else:
            print(f"❌ Error: {result.get('message', 'Unknown error')}")

if __name__ == "__main__":
    test()

