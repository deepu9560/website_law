    #!/usr/bin/env python3
"""
Demo script to showcase Machine Learning features in Legal Assistant
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_ml_features():
    """Test ML prediction features"""
    
    print("🤖 MACHINE LEARNING LEGAL PREDICTOR DEMO")
    print("=" * 60)
    
    try:
        from ml_predictor import LegalMLPredictor
        
        # Initialize ML predictor
        print("🔄 Initializing ML models...")
        predictor = LegalMLPredictor()
        print("✅ ML models initialized successfully!")
        
        # Test cases for prediction
        test_cases = [
            {
                "title": "Property Dispute - Hindi",
                "text": "मेरा landlord मेरी security deposit वापस नहीं कर रहा है तीन महीने हो गए हैं lease agreement में लिखा था कि 30 दिन में वापस करेगा",
                "details": {"case_type": "Civil", "complexity": "Low"}
            },
            {
                "title": "Theft Case - English", 
                "text": "Someone broke into my house and stole jewelry worth 2 lakh rupees I have filed police complaint but no action taken yet",
                "details": {"case_type": "Criminal", "complexity": "Medium"}
            },
            {
                "title": "Employment Termination",
                "text": "I was fired from my job without any notice period or severance pay after working for 2 years company says budget cuts",
                "details": {"case_type": "Civil", "complexity": "Medium"}
            },
            {
                "title": "Domestic Violence - Hindi",
                "text": "मेरे पति मुझे मारते हैं और धमकी देते हैं मैं डरी हुई हूं पुलिस में शिकायत करना चाहती हूं",
                "details": {"case_type": "Criminal", "complexity": "Medium"}
            },
            {
                "title": "Online Fraud",
                "text": "Someone cheated me through online investment scheme promised high returns but disappeared with my 5 lakh rupees",
                "details": {"case_type": "Criminal", "complexity": "High"}
            }
        ]
        
        for i, case in enumerate(test_cases, 1):
            print(f"\n{'='*20} Test Case {i}: {case['title']} {'='*20}")
            print(f"Query: {case['text']}")
            print("\n" + "-" * 60)
            
            # Get ML prediction
            prediction = predictor.predict_case_outcome(case['text'], case['details'])
            
            # Display results
            print_ml_prediction(prediction)
            
            print("\n" + "=" * 80)
        
        # Test clustering
        print("\n🔍 CASE CLUSTERING ANALYSIS")
        print("=" * 60)
        
        clustering_cases = [
            "property dispute landlord tenant",
            "theft burglary house robbery", 
            "employment termination wrongful dismissal",
            "domestic violence husband wife",
            "fraud cheating online scam"
        ]
        
        for case_text in clustering_cases:
            features = predictor.vectorizer.transform([case_text])
            cluster_id = predictor.case_clusterer.predict(features.toarray())[0]
            print(f"Case: {case_text}")
            print(f"Cluster ID: {cluster_id}")
            print("-" * 40)
        
    except ImportError:
        print("❌ ML libraries not installed. Install with:")
        print("pip install scikit-learn pandas numpy")
    except Exception as e:
        print(f"❌ Error in ML demo: {str(e)}")

def print_ml_prediction(prediction):
    """Print ML prediction results in a formatted way"""
    
    if "error" in prediction:
        print(f"❌ Error: {prediction['error']}")
        return
    
    print("🎯 ML PREDICTION RESULTS:")
    print(f"   Predicted Outcome: {prediction['predicted_outcome']}")
    print(f"   Confidence: {prediction['confidence']:.1%}")
    print(f"   Success Rate: {prediction['success_rate']:.1f}%")
    
    print("\n📊 OUTCOME PROBABILITIES:")
    for outcome, prob in prediction['probabilities'].items():
        bar_length = int(prob * 20)  # Scale to 20 chars
        bar = "█" * bar_length + "░" * (20 - bar_length)
        print(f"   {outcome:12}: {bar} {prob:.1%}")
    
    print(f"\n🏷️ Case Cluster: {prediction['cluster_id']}")
    
    if prediction.get('risk_factors'):
        print("\n⚠️ RISK FACTORS:")
        for risk in prediction['risk_factors']:
            print(f"   • {risk}")
    
    if prediction.get('recommendations'):
        print("\n💡 AI RECOMMENDATIONS:")
        for rec in prediction['recommendations']:
            print(f"   • {rec}")
    
    details = prediction.get('prediction_details', {})
    if details:
        print(f"\n📋 ADDITIONAL DETAILS:")
        print(f"   Timeline: {details.get('timeline_estimate', 'N/A')}")
        print(f"   Cost: {details.get('cost_estimate', 'N/A')}")
        print(f"   Confidence Level: {details.get('confidence_level', 'N/A')}")

def test_with_legal_assistant():
    """Test ML integration with Legal Assistant"""
    
    print("\n🏛️ TESTING ML INTEGRATION WITH LEGAL ASSISTANT")
    print("=" * 60)
    
    try:
        from legal_assistant import LegalAssistant
        
        legal_assistant = LegalAssistant()
        
        if legal_assistant.ml_enabled:
            print("✅ ML integration successful!")
            
            # Test query
            test_query = "मेरे घर में चोरी हुई है और चोर ने मेरे गहने और पैसे चुराए हैं मैं क्या कानूनी कार्रवाई कर सकता हूं कौन सी IPC धारा लगेगी"
            
            print(f"\nTest Query: {test_query}")
            print("\n" + "-" * 60)
            
            # Get analysis with ML
            analysis = legal_assistant.analyze_legal_issue(test_query)
            
            print("📋 LEGAL ANALYSIS WITH ML:")
            print(f"   Case Type: {analysis['case_type']}")
            print(f"   IPC Sections: {len(analysis.get('ipc_sections', []))}")
            print(f"   ML Enabled: {analysis.get('ml_enabled', False)}")
            
            if analysis.get('ml_prediction'):
                ml_pred = analysis['ml_prediction']
                print(f"   ML Outcome: {ml_pred['predicted_outcome']}")
                print(f"   ML Confidence: {ml_pred['confidence']:.1%}")
                print(f"   Success Rate: {ml_pred['success_rate']:.1f}%")
            
        else:
            print("⚠️ ML integration not available")
            
    except Exception as e:
        print(f"❌ Error testing integration: {str(e)}")

if __name__ == "__main__":
    print("Starting ML Demo for Legal Assistant...")
    
    try:
        # Test ML features
        test_ml_features()
        
        # Test integration
        test_with_legal_assistant()
        
        print("\n" + "=" * 60)
        print("✅ ML Demo completed successfully!")
        print("🌐 Visit http://localhost:8502 to see ML predictions in action!")
        print("🤖 Features: Outcome Prediction, Success Rate, Risk Analysis")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Demo failed: {str(e)}")
        print("💡 Make sure to install ML libraries: pip install scikit-learn pandas numpy")
        sys.exit(1)
