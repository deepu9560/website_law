#!/usr/bin/env python3
"""
Test script to demonstrate enhanced win/loss probability display
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant

def test_win_loss_display():
    """Test the enhanced win/loss probability display"""
    
    print("🎯 TESTING WIN/LOSS PROBABILITY DISPLAY")
    print("=" * 60)
    
    legal_assistant = LegalAssistant()
    
    # Test cases with different expected outcomes
    test_cases = [
        {
            "title": "🏆 High Winning Case - Property Dispute",
            "query": "मेरा landlord मेरी security deposit वापस नहीं कर रहा है मेरे पास सभी documents हैं lease agreement भी है",
            "expected_win": "High (70%+)"
        },
        {
            "title": "⚖️ Moderate Case - Employment Issue", 
            "query": "I was terminated from job without proper notice but company says budget cuts",
            "expected_win": "Moderate (50-70%)"
        },
        {
            "title": "⚠️ Challenging Case - Complex Fraud",
            "query": "Someone cheated me in complex investment scheme but I have limited evidence",
            "expected_win": "Low (<50%)"
        },
        {
            "title": "🚨 Criminal Case - Theft",
            "query": "मेरे घर में चोरी हुई है गहने चुराए गए हैं police complaint की है",
            "expected_win": "Variable"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n{'='*20} Test Case {i}: {case['title']} {'='*20}")
        print(f"Query: {case['query']}")
        print(f"Expected: {case['expected_win']}")
        print("\n" + "-" * 70)
        
        try:
            analysis = legal_assistant.analyze_legal_issue(case['query'])
            
            if analysis.get('ml_enabled') and analysis.get('ml_prediction'):
                ml_pred = analysis['ml_prediction']
                
                # Calculate win/loss chances
                favorable_chance = ml_pred['probabilities'].get('Favorable', 0) * 100
                partial_chance = ml_pred['probabilities'].get('Partial', 0) * 100
                unfavorable_chance = ml_pred['probabilities'].get('Unfavorable', 0) * 100
                
                winning_chance = favorable_chance + partial_chance
                losing_chance = unfavorable_chance
                
                print("🤖 ML PREDICTION RESULTS:")
                print(f"   🎯 Main Outcome: {ml_pred['predicted_outcome']} ({ml_pred['confidence']:.1%} confidence)")
                print(f"   📊 Success Rate: {ml_pred['success_rate']:.1f}%")
                
                print(f"\n📈 WIN/LOSS BREAKDOWN:")
                print(f"   🏆 WINNING CHANCES: {winning_chance:.1f}%")
                print(f"      ├─ Complete Win (Favorable): {favorable_chance:.1f}%")
                print(f"      └─ Partial Win (Settlement): {partial_chance:.1f}%")
                print(f"   ❌ LOSING CHANCES: {losing_chance:.1f}%")
                
                # Risk assessment
                if winning_chance >= 70:
                    risk_level = "🟢 LOW RISK - Excellent chances!"
                elif winning_chance >= 50:
                    risk_level = "🟡 MODERATE RISK - Balanced case"
                else:
                    risk_level = "🔴 HIGH RISK - Challenging case"
                
                print(f"\n🎯 RISK ASSESSMENT: {risk_level}")
                
                # Detailed probability bars (text representation)
                print(f"\n📊 VISUAL PROBABILITY:")
                
                # Favorable bar
                fav_bar = "█" * int(favorable_chance / 5) + "░" * (20 - int(favorable_chance / 5))
                print(f"   Favorable:   {fav_bar} {favorable_chance:.1f}%")
                
                # Partial bar
                part_bar = "█" * int(partial_chance / 5) + "░" * (20 - int(partial_chance / 5))
                print(f"   Partial:     {part_bar} {partial_chance:.1f}%")
                
                # Unfavorable bar
                unfav_bar = "█" * int(unfavorable_chance / 5) + "░" * (20 - int(unfavorable_chance / 5))
                print(f"   Unfavorable: {unfav_bar} {unfavorable_chance:.1f}%")
                
                # Recommendations based on chances
                print(f"\n💡 RECOMMENDATION:")
                if winning_chance >= 70:
                    print("   ✅ Proceed with confidence! Strong case.")
                elif winning_chance >= 50:
                    print("   ⚖️ Consider settlement options. Balanced outcome.")
                else:
                    print("   ⚠️ Seek expert legal advice. High-risk case.")
                
                # Timeline and cost
                details = ml_pred.get('prediction_details', {})
                if details:
                    print(f"\n⏱️ ESTIMATES:")
                    print(f"   📅 Timeline: {details.get('timeline_estimate', 'N/A')}")
                    print(f"   💰 Cost: {details.get('cost_estimate', 'N/A')}")
                
            else:
                print("❌ ML prediction not available")
                
        except Exception as e:
            print(f"❌ Error: {str(e)}")
        
        print("\n" + "=" * 80)

def test_probability_calculations():
    """Test probability calculation logic"""
    
    print(f"\n🧮 TESTING PROBABILITY CALCULATIONS")
    print("=" * 50)
    
    # Sample probability scenarios
    scenarios = [
        {
            "name": "Strong Case",
            "probabilities": {"Favorable": 0.8, "Partial": 0.15, "Unfavorable": 0.05},
            "expected": "High winning chance"
        },
        {
            "name": "Balanced Case", 
            "probabilities": {"Favorable": 0.4, "Partial": 0.35, "Unfavorable": 0.25},
            "expected": "Moderate winning chance"
        },
        {
            "name": "Weak Case",
            "probabilities": {"Favorable": 0.2, "Partial": 0.25, "Unfavorable": 0.55},
            "expected": "Low winning chance"
        },
        {
            "name": "Settlement Likely",
            "probabilities": {"Favorable": 0.3, "Partial": 0.6, "Unfavorable": 0.1},
            "expected": "High partial success"
        }
    ]
    
    for scenario in scenarios:
        probs = scenario['probabilities']
        
        favorable_chance = probs.get('Favorable', 0) * 100
        partial_chance = probs.get('Partial', 0) * 100
        unfavorable_chance = probs.get('Unfavorable', 0) * 100
        
        winning_chance = favorable_chance + partial_chance
        losing_chance = unfavorable_chance
        
        print(f"\n📊 {scenario['name']}:")
        print(f"   Expected: {scenario['expected']}")
        print(f"   Winning: {winning_chance:.1f}% (Favorable: {favorable_chance:.1f}% + Partial: {partial_chance:.1f}%)")
        print(f"   Losing: {losing_chance:.1f}%")
        
        # Validation
        total = favorable_chance + partial_chance + unfavorable_chance
        if abs(total - 100) < 0.1:
            print(f"   ✅ Probabilities sum to 100%")
        else:
            print(f"   ❌ Probabilities sum to {total:.1f}%")

if __name__ == "__main__":
    print("Testing Enhanced Win/Loss Probability Display...")
    
    try:
        test_win_loss_display()
        test_probability_calculations()
        
        print("\n" + "=" * 60)
        print("✅ WIN/LOSS PROBABILITY TEST COMPLETED!")
        print("🎯 Features Demonstrated:")
        print("   📊 Detailed win/loss percentage breakdown")
        print("   🏆 Winning chances (Favorable + Partial)")
        print("   ❌ Losing chances (Unfavorable)")
        print("   📈 Visual probability bars")
        print("   🎯 Risk assessment levels")
        print("   💡 Smart recommendations")
        print("\n🌐 Visit http://localhost:8501 to see the enhanced display!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        sys.exit(1)
