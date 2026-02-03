#!/usr/bin/env python3
"""
Enhanced Demo showcasing all advanced features of Indian Legal Assistant AI
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant import LegalAssistant

def test_enhanced_features():
    """Test all enhanced features including detailed IPC sections"""
    
    print("🚀 ENHANCED INDIAN LEGAL ASSISTANT AI - COMPLETE DEMO")
    print("=" * 70)
    
    # Initialize Legal Assistant
    legal_assistant = LegalAssistant()
    
    # Enhanced test cases with various scenarios
    test_cases = [
        {
            "title": "🏠 Property Dispute (Hindi)",
            "query": "मेरा मकान मालिक मेरी जमानत राशि 50000 रुपये वापस नहीं कर रहा है तीन महीने हो गए हैं lease agreement में साफ लिखा था कि 30 दिन में वापस करेगा मेरे पास सभी documents हैं",
            "expected_ipc": "Contract Act violations",
            "case_type": "Civil"
        },
        {
            "title": "🔴 Theft Case (Mixed Language)",
            "query": "मेरे घर में चोरी हुई है thieves ने मेरे gold jewelry और 2 lakh cash चुराया है मैंने police complaint की है but no action taken कौन सी IPC section लगेगी",
            "expected_ipc": "Section 379, 380",
            "case_type": "Criminal"
        },
        {
            "title": "💼 Employment Termination (English)",
            "query": "I was wrongfully terminated from my job without any notice period or severance pay after working for 3 years company says budget cuts but I think it's discrimination",
            "expected_ipc": "Labor law violations",
            "case_type": "Civil"
        },
        {
            "title": "👩 Domestic Violence (Hindi)",
            "query": "मेरे पति मुझे रोज मारते हैं और धमकी देते हैं कि घर से निकाल देंगे मैं बहुत डरी हुई हूं police में complaint करना चाहती हूं कौन सा कानून मेरी मदद करेगा",
            "expected_ipc": "Section 498A, 323, 506",
            "case_type": "Criminal"
        },
        {
            "title": "💰 Online Fraud (English)",
            "query": "Someone cheated me through online investment scheme they promised 30% returns but disappeared with my 5 lakh rupees I have all WhatsApp chats and bank statements as evidence",
            "expected_ipc": "Section 420, 406",
            "case_type": "Criminal"
        },
        {
            "title": "🚗 Road Accident (Mixed)",
            "query": "मेरी car accident हुई है दूसरी गाड़ी वाले ने red light jump की थी मेरी injury हुई है और car भी damage हो गई insurance company claim reject कर रही है",
            "expected_ipc": "Motor Vehicle Act, Negligence",
            "case_type": "Civil"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n{'='*25} Test Case {i}: {case['title']} {'='*25}")
        print(f"📝 Query: {case['query']}")
        print(f"🎯 Expected: {case['expected_ipc']} ({case['case_type']})")
        print("\n" + "-" * 80)
        
        try:
            # Get comprehensive analysis
            analysis = legal_assistant.analyze_legal_issue(case['query'])
            
            # Display enhanced results
            print_enhanced_analysis(analysis, i)
            
        except Exception as e:
            print(f"❌ Error analyzing case {i}: {str(e)}")
        
        print("\n" + "=" * 90)

def print_enhanced_analysis(analysis, case_num):
    """Print enhanced analysis with all new features"""
    
    # Language Detection
    lang = "🇮🇳 Hindi" if analysis.get('is_hindi') else "🇬🇧 English"
    print(f"🌐 Language Detected: {lang}")
    
    # Case Summary
    print(f"\n📋 CASE SUMMARY:")
    print(f"   {analysis['summary']}")
    
    # Enhanced IPC Sections Display
    if analysis.get('ipc_sections'):
        print(f"\n🚨 DETAILED IPC SECTIONS ANALYSIS:")
        print(f"   Found {len(analysis['ipc_sections'])} applicable sections:")
        
        for i, section in enumerate(analysis['ipc_sections'], 1):
            print(f"\n   {i}. {section['section']} - {section['title']}")
            print(f"      📖 Description: {section['description']}")
            print(f"      ⚖️ Punishment: {section['punishment']}")
            print(f"      🏛️ Bail Status: {section['bail']}")
            print(f"      📋 FIR Type: {section['fir_type']}")
            print(f"      {'─' * 60}")
    else:
        print(f"\n🚨 IPC SECTIONS: No specific criminal sections identified")
    
    # ML Predictions
    if analysis.get('ml_enabled') and analysis.get('ml_prediction'):
        ml_pred = analysis['ml_prediction']
        print(f"\n🤖 MACHINE LEARNING ANALYSIS:")
        print(f"   🎯 Predicted Outcome: {ml_pred['predicted_outcome']}")
        print(f"   📊 Confidence Level: {ml_pred['confidence']:.1%}")
        print(f"   📈 Success Rate: {ml_pred['success_rate']:.1f}%")
        
        print(f"\n   📊 Detailed Probabilities:")
        for outcome, prob in ml_pred['probabilities'].items():
            bar_length = int(prob * 30)
            bar = "█" * bar_length + "░" * (30 - bar_length)
            print(f"      {outcome:12}: {bar} {prob:.1%}")
        
        if ml_pred.get('risk_factors'):
            print(f"\n   ⚠️ Risk Factors:")
            for risk in ml_pred['risk_factors']:
                print(f"      • {risk}")
        
        if ml_pred.get('recommendations'):
            print(f"\n   💡 AI Recommendations:")
            for rec in ml_pred['recommendations']:
                print(f"      • {rec}")
        
        details = ml_pred.get('prediction_details', {})
        if details:
            print(f"\n   📋 Additional Details:")
            print(f"      ⏱️ Timeline: {details.get('timeline_estimate', 'N/A')}")
            print(f"      💰 Cost: {details.get('cost_estimate', 'N/A')}")
    else:
        print(f"\n🤖 ML ANALYSIS: Not available")
    
    # Legal Analysis
    print(f"\n⚖️ APPLICABLE LAWS:")
    if analysis['applicable_laws']:
        for law in analysis['applicable_laws']:
            print(f"   • {law['name']} ({law['category'].replace('_', ' ').title()})")
    else:
        print(f"   • General legal principles apply")
    
    print(f"\n✅ YOUR RIGHTS (Top 3):")
    for right in analysis['rights'][:3]:
        print(f"   • {right}")
    
    print(f"\n📌 RECOMMENDED ACTIONS (Top 3):")
    for action in analysis['suggested_actions'][:3]:
        print(f"   • {action}")
    
    print(f"\n❗ CASE TYPE: {analysis['case_type']}")

def test_specific_ipc_detection():
    """Test specific IPC section detection"""
    
    print(f"\n🔍 SPECIFIC IPC SECTION DETECTION TEST")
    print("=" * 60)
    
    ipc_test_cases = [
        ("चोरी", "Theft - Should detect Section 379, 380"),
        ("हत्या", "Murder - Should detect Section 302, 307"),
        ("बलात्कार", "Rape - Should detect Section 376"),
        ("धोखाधड़ी", "Fraud - Should detect Section 420, 406"),
        ("घरेलू हिंसा", "Domestic Violence - Should detect Section 498A"),
        ("अपहरण", "Kidnapping - Should detect Section 363, 366"),
    ]
    
    legal_assistant = LegalAssistant()
    
    for hindi_term, description in ipc_test_cases:
        query = f"मेरे साथ {hindi_term} हुई है कौन सी IPC धारा लगेगी"
        print(f"\nTest: {description}")
        print(f"Query: {query}")
        
        analysis = legal_assistant.analyze_legal_issue(query)
        
        if analysis.get('ipc_sections'):
            print(f"✅ Detected {len(analysis['ipc_sections'])} sections:")
            for section in analysis['ipc_sections']:
                print(f"   🔴 {section['section']} - {section['title']}")
        else:
            print(f"❌ No IPC sections detected")
        
        print("-" * 50)

if __name__ == "__main__":
    print("Starting Enhanced Demo with all advanced features...")
    
    try:
        # Test enhanced features
        test_enhanced_features()
        
        # Test specific IPC detection
        test_specific_ipc_detection()
        
        print("\n" + "=" * 70)
        print("✅ ENHANCED DEMO COMPLETED SUCCESSFULLY!")
        print("🌟 Features Demonstrated:")
        print("   🤖 Machine Learning Predictions")
        print("   🚨 Detailed IPC Section Analysis")
        print("   🇮🇳 Full Hindi Language Support")
        print("   📊 Success Rate Calculations")
        print("   ⚠️ Risk Factor Analysis")
        print("   💡 AI-Generated Recommendations")
        print("   🎯 Case Outcome Predictions")
        print("\n🌐 Visit http://localhost:8502 for the beautiful web interface!")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Demo failed: {str(e)}")
        sys.exit(1)
