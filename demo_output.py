#!/usr/bin/env python3
"""
Demo script to show the beautiful output of Indian Legal Assistant AI
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant
from utils import format_response

def demo_analysis():
    """Demonstrate the professional analysis output"""
    
    print("🏛️ INDIAN LEGAL ASSISTANT AI - DEMO OUTPUT")
    print("=" * 60)
    
    # Sample query
    sample_query = """My landlord is not returning my security deposit of ₹50,000 even after 3 months of vacating the property. The lease agreement clearly mentioned it would be returned within 30 days. I have all the documents including the lease agreement, rent receipts, and email communications. What legal action can I take to recover my deposit?"""
    
    print("📝 SAMPLE QUERY:")
    print(f"   {sample_query}")
    print("\n" + "=" * 60)
    print("🔍 ANALYZING...")
    print("=" * 60)
    
    # Initialize and analyze
    legal_assistant = LegalAssistant()
    analysis = legal_assistant.analyze_legal_issue(sample_query)
    
    # Display beautiful formatted output
    print("\n🧾 SUMMARY OF PROBLEM:")
    print(f"   {analysis['summary']}")
    
    print("\n⚖️ APPLICABLE LAWS & SECTIONS:")
    if analysis['applicable_laws']:
        for i, law in enumerate(analysis['applicable_laws'], 1):
            print(f"   {i}. {law['name']} ({law['category'].replace('_', ' ').title()})")
            for section in law['sections'][:3]:
                print(f"      • {section}")
            if len(law['sections']) > 3:
                print(f"      • ... and {len(law['sections']) - 3} more sections")
    else:
        print("   No specific laws identified.")
    
    print("\n✅ YOUR LEGAL RIGHTS:")
    for i, right in enumerate(analysis['rights'][:6], 1):
        print(f"   {i}. {right}")
    
    print("\n⚠️ POSSIBLE CONSEQUENCES:")
    print("   ✅ POSITIVE OUTCOMES:")
    for outcome in analysis['consequences']['positive'][:3]:
        print(f"      + {outcome}")
    
    print("   ⚠️ POTENTIAL CHALLENGES:")
    for outcome in analysis['consequences']['negative'][:3]:
        print(f"      - {outcome}")
    
    print("\n📌 RECOMMENDED ACTION PLAN:")
    for i, action in enumerate(analysis['suggested_actions'], 1):
        print(f"   {i}. {action}")
    
    print(f"\n❗ LEGAL CASE TYPE: {analysis['case_type']}")
    
    print("\n📢 DISCLAIMER:")
    print("   This is AI-generated advice for informational purposes only.")
    print("   Please consult a certified lawyer before taking legal action.")
    
    print("\n" + "=" * 60)
    print("✅ ANALYSIS COMPLETE!")
    print("🌐 Visit http://localhost:8502 to see the beautiful web interface!")
    print("=" * 60)

if __name__ == "__main__":
    demo_analysis()
