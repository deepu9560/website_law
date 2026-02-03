#!/usr/bin/env python3
"""
Machine Learning Predictor for Legal Case Outcomes
Uses Supervised Learning, Unsupervised Learning, and Clustering
"""

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder
import pickle
import os
import re
from typing import Dict, List, Tuple, Any

class LegalMLPredictor:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.outcome_classifier = RandomForestClassifier(n_estimators=100, random_state=42)
        self.case_clusterer = KMeans(n_clusters=8, random_state=42)
        self.label_encoder = LabelEncoder()
        self.is_trained = False
        
        # Initialize with synthetic training data
        self._create_training_data()
        self._train_models()
    
    def _create_training_data(self):
        """Create synthetic training data for legal cases"""
        
        # Synthetic legal case data with outcomes
        training_cases = [
            # Property/Rent cases
            {"text": "landlord not returning security deposit lease agreement violation", "outcome": "Favorable", "case_type": "Civil", "complexity": "Low"},
            {"text": "property dispute boundary encroachment neighbor illegal construction", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "rent control act violation illegal eviction tenant rights", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "property registration fraud fake documents title dispute", "outcome": "Unfavorable", "case_type": "Criminal", "complexity": "High"},
            
            # Employment cases
            {"text": "wrongful termination without notice labor law violation", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "workplace harassment discrimination gender bias complaint", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "salary not paid for months labor commissioner complaint", "outcome": "Favorable", "case_type": "Civil", "complexity": "Low"},
            {"text": "industrial accident compensation claim employer negligence", "outcome": "Partial", "case_type": "Civil", "complexity": "High"},
            
            # Criminal cases
            {"text": "theft burglary house robbery stolen jewelry money", "outcome": "Favorable", "case_type": "Criminal", "complexity": "Medium"},
            {"text": "domestic violence husband wife assault police complaint", "outcome": "Favorable", "case_type": "Criminal", "complexity": "Medium"},
            {"text": "fraud cheating online investment scam money lost", "outcome": "Partial", "case_type": "Criminal", "complexity": "High"},
            {"text": "cybercrime hacking bank account unauthorized transaction", "outcome": "Unfavorable", "case_type": "Criminal", "complexity": "High"},
            
            # Consumer cases
            {"text": "defective product warranty claim consumer forum complaint", "outcome": "Favorable", "case_type": "Civil", "complexity": "Low"},
            {"text": "service deficiency insurance claim rejection unfair practice", "outcome": "Partial", "case_type": "Civil", "complexity": "Medium"},
            {"text": "medical negligence hospital doctor malpractice compensation", "outcome": "Partial", "case_type": "Civil", "complexity": "High"},
            
            # Family cases
            {"text": "divorce mutual consent maintenance alimony child custody", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "dowry harassment in-laws torture mental cruelty", "outcome": "Favorable", "case_type": "Criminal", "complexity": "Medium"},
            {"text": "inheritance property will dispute family conflict", "outcome": "Partial", "case_type": "Civil", "complexity": "High"},
            
            # Contract cases
            {"text": "breach of contract payment default business dispute", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "partnership dispute profit sharing agreement violation", "outcome": "Partial", "case_type": "Civil", "complexity": "High"},
            
            # More complex cases
            {"text": "corruption bribery government official public servant", "outcome": "Unfavorable", "case_type": "Criminal", "complexity": "High"},
            {"text": "tax evasion income tax notice penalty assessment", "outcome": "Unfavorable", "case_type": "Civil", "complexity": "High"},
            {"text": "environmental pollution factory waste water contamination", "outcome": "Partial", "case_type": "Civil", "complexity": "High"},
            
            # Additional cases for better training
            {"text": "motor vehicle accident insurance claim third party", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "bank loan default recovery notice legal action", "outcome": "Unfavorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "intellectual property copyright infringement trademark", "outcome": "Partial", "case_type": "Civil", "complexity": "High"},
        ]
        
        # Convert to DataFrame
        self.training_data = pd.DataFrame(training_cases)
        
        # Add Hindi translations and mixed cases
        hindi_cases = [
            {"text": "मकान मालिक जमानत राशि वापस नहीं कर रहा किराया समझौता", "outcome": "Favorable", "case_type": "Civil", "complexity": "Low"},
            {"text": "चोरी घर में गहने पैसे चुराए गए पुलिस शिकायत", "outcome": "Favorable", "case_type": "Criminal", "complexity": "Medium"},
            {"text": "पति द्वारा मारपीट घरेलू हिंसा महिला सुरक्षा", "outcome": "Favorable", "case_type": "Criminal", "complexity": "Medium"},
            {"text": "नौकरी से बर्खास्तगी बिना नोटिस श्रम कानून", "outcome": "Favorable", "case_type": "Civil", "complexity": "Medium"},
            {"text": "धोखाधड़ी ऑनलाइन निवेश पैसा गायब साइबर क्राइम", "outcome": "Partial", "case_type": "Criminal", "complexity": "High"},
        ]
        
        hindi_df = pd.DataFrame(hindi_cases)
        self.training_data = pd.concat([self.training_data, hindi_df], ignore_index=True)
    
    def _train_models(self):
        """Train the ML models"""
        
        # Prepare features and labels
        X_text = self.training_data['text'].values
        y_outcome = self.training_data['outcome'].values
        
        # Vectorize text data
        X_features = self.vectorizer.fit_transform(X_text)
        
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y_outcome)
        
        # Train outcome classifier
        self.outcome_classifier.fit(X_features, y_encoded)
        
        # Train case clusterer
        self.case_clusterer.fit(X_features.toarray())
        
        self.is_trained = True
        
        # Save models
        self._save_models()
    
    def predict_case_outcome(self, case_text: str, case_details: Dict) -> Dict[str, Any]:
        """Predict case outcome using supervised learning"""
        
        if not self.is_trained:
            return {"error": "Models not trained"}
        
        # Preprocess text
        processed_text = self._preprocess_text(case_text)
        
        # Vectorize
        text_features = self.vectorizer.transform([processed_text])
        
        # Predict outcome
        outcome_proba = self.outcome_classifier.predict_proba(text_features)[0]
        outcome_pred = self.outcome_classifier.predict(text_features)[0]
        
        # Get outcome label
        outcome_label = self.label_encoder.inverse_transform([outcome_pred])[0]
        
        # Get probabilities for each outcome
        outcome_classes = self.label_encoder.classes_
        outcome_probabilities = {
            outcome_classes[i]: float(outcome_proba[i]) 
            for i in range(len(outcome_classes))
        }
        
        # Find similar cases using clustering
        cluster_id = self.case_clusterer.predict(text_features.toarray())[0]
        similar_cases = self._find_similar_cases(cluster_id)
        
        # Calculate success rate
        success_rate = self._calculate_success_rate(case_details, outcome_probabilities)
        
        # Generate detailed prediction
        prediction_details = self._generate_prediction_details(
            outcome_label, outcome_probabilities, success_rate, case_details
        )
        
        return {
            "predicted_outcome": outcome_label,
            "confidence": max(outcome_probabilities.values()),
            "probabilities": outcome_probabilities,
            "success_rate": success_rate,
            "cluster_id": int(cluster_id),
            "similar_cases": similar_cases,
            "prediction_details": prediction_details,
            "risk_factors": self._identify_risk_factors(case_text, case_details),
            "recommendations": self._generate_ml_recommendations(outcome_label, success_rate)
        }
    
    def _preprocess_text(self, text: str) -> str:
        """Preprocess text for ML"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters
        text = re.sub(r'[^\w\s]', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Hindi to English keyword mapping for ML
        hindi_keywords = {
            'चोरी': 'theft', 'हत्या': 'murder', 'धोखाधड़ी': 'fraud',
            'मकान मालिक': 'landlord', 'किराया': 'rent', 'जमानत': 'deposit',
            'नौकरी': 'job', 'बर्खास्तगी': 'termination', 'पति': 'husband',
            'घरेलू हिंसा': 'domestic violence', 'मारपीट': 'assault'
        }
        
        for hindi, english in hindi_keywords.items():
            text = text.replace(hindi, english)
        
        return text
    
    def _find_similar_cases(self, cluster_id: int) -> List[str]:
        """Find similar cases in the same cluster"""
        # Get cases in the same cluster
        cluster_cases = []
        
        # This is a simplified version - in real implementation,
        # you would have a database of historical cases
        case_examples = {
            0: ["Property disputes with favorable outcomes", "Rent agreement violations"],
            1: ["Employment termination cases", "Workplace harassment"],
            2: ["Theft and burglary cases", "Property crimes"],
            3: ["Domestic violence cases", "Family disputes"],
            4: ["Consumer complaints", "Service deficiency"],
            5: ["Contract breaches", "Business disputes"],
            6: ["Fraud and cheating cases", "Financial crimes"],
            7: ["Complex legal matters", "High-stakes litigation"]
        }
        
        return case_examples.get(cluster_id, ["Similar cases found"])
    
    def _calculate_success_rate(self, case_details: Dict, probabilities: Dict) -> float:
        """Calculate success rate based on case details and ML predictions"""

        # Base rate from favorable + partial outcomes
        favorable_rate = probabilities.get('Favorable', 0.0) * 100
        partial_rate = probabilities.get('Partial', 0.0) * 100
        base_rate = favorable_rate + (partial_rate * 0.5)  # Partial success counts as 50%

        # Adjust based on case complexity
        complexity = case_details.get('case_type', 'Civil')
        if complexity == 'Criminal':
            base_rate *= 0.85  # Criminal cases are generally harder
        elif 'Mixed' in complexity:
            base_rate *= 0.9   # Mixed cases have moderate difficulty

        # Adjust based on evidence quality (simulated)
        evidence_score = 0.8  # This would be calculated from actual evidence
        base_rate *= evidence_score

        # Ensure realistic range
        return max(min(base_rate, 95.0), 15.0)  # Cap between 15% and 95%
    
    def _identify_risk_factors(self, case_text: str, case_details: Dict) -> List[str]:
        """Identify risk factors that might affect case outcome"""
        
        risk_factors = []
        text_lower = case_text.lower()
        
        # High-risk keywords
        high_risk_keywords = [
            'corruption', 'bribery', 'tax evasion', 'money laundering',
            'murder', 'serious assault', 'rape', 'kidnapping'
        ]
        
        for keyword in high_risk_keywords:
            if keyword in text_lower:
                risk_factors.append(f"High-risk case type: {keyword}")
        
        # Complexity factors
        if case_details.get('case_type') == 'Criminal':
            risk_factors.append("Criminal cases have lower success rates")
        
        # Evidence factors
        if 'no evidence' in text_lower or 'no witness' in text_lower:
            risk_factors.append("Lack of evidence may affect outcome")
        
        if 'no documents' in text_lower:
            risk_factors.append("Missing documentation is a risk factor")
        
        return risk_factors
    
    def _generate_prediction_details(self, outcome: str, probabilities: Dict, 
                                   success_rate: float, case_details: Dict) -> Dict:
        """Generate detailed prediction explanation"""
        
        details = {
            "outcome_explanation": "",
            "confidence_level": "",
            "timeline_estimate": "",
            "cost_estimate": "",
            "success_factors": []
        }
        
        # Outcome explanation
        if outcome == "Favorable":
            details["outcome_explanation"] = "आपके मामले में सफलता की अच्छी संभावना है / High probability of favorable outcome"
        elif outcome == "Partial":
            details["outcome_explanation"] = "आंशिक सफलता की संभावना है / Partial success likely"
        else:
            details["outcome_explanation"] = "चुनौतीपूर्ण मामला है / Challenging case with uncertain outcome"
        
        # Confidence level
        max_prob = max(probabilities.values())
        if max_prob > 0.8:
            details["confidence_level"] = "उच्च विश्वास / High Confidence"
        elif max_prob > 0.6:
            details["confidence_level"] = "मध्यम विश्वास / Medium Confidence"
        else:
            details["confidence_level"] = "कम विश्वास / Low Confidence"
        
        # Timeline estimate
        case_type = case_details.get('case_type', 'Civil')
        if case_type == 'Criminal':
            details["timeline_estimate"] = "1-3 साल / 1-3 years"
        else:
            details["timeline_estimate"] = "6 महीने - 2 साल / 6 months - 2 years"
        
        # Cost estimate
        details["cost_estimate"] = "₹50,000 - ₹5,00,000 (मामले की जटिलता के आधार पर)"
        
        return details
    
    def _generate_ml_recommendations(self, outcome: str, success_rate: float) -> List[str]:
        """Generate ML-based recommendations"""
        
        recommendations = []
        
        if outcome == "Favorable" and success_rate > 70:
            recommendations.extend([
                "🎯 मजबूत मामला - तुरंत कानूनी कार्रवाई करें / Strong case - proceed with legal action",
                "📋 सभी दस्तावेज व्यवस्थित करें / Organize all documents",
                "⚖️ अनुभवी वकील से सलाह लें / Consult experienced lawyer"
            ])
        elif outcome == "Partial":
            recommendations.extend([
                "🤝 समझौते की कोशिश करें / Try for settlement",
                "📊 मामले को मजबूत बनाने के लिए और सबूत इकट्ठे करें / Gather more evidence",
                "💡 वैकल्पिक विवाद समाधान पर विचार करें / Consider alternative dispute resolution"
            ])
        else:
            recommendations.extend([
                "⚠️ मामला चुनौतीपूर्ण है - सावधानी से आगे बढ़ें / Challenging case - proceed carefully",
                "🔍 कानूनी विकल्पों की गहरी समीक्षा करें / Deep review of legal options",
                "💰 लागत-लाभ विश्लेषण करें / Cost-benefit analysis required"
            ])
        
        return recommendations
    
    def _save_models(self):
        """Save trained models"""
        models_dir = "ml_models"
        os.makedirs(models_dir, exist_ok=True)
        
        try:
            with open(f"{models_dir}/vectorizer.pkl", "wb") as f:
                pickle.dump(self.vectorizer, f)
            
            with open(f"{models_dir}/outcome_classifier.pkl", "wb") as f:
                pickle.dump(self.outcome_classifier, f)
            
            with open(f"{models_dir}/case_clusterer.pkl", "wb") as f:
                pickle.dump(self.case_clusterer, f)
            
            with open(f"{models_dir}/label_encoder.pkl", "wb") as f:
                pickle.dump(self.label_encoder, f)
                
        except Exception as e:
            print(f"Error saving models: {e}")
    
    def load_models(self):
        """Load pre-trained models"""
        models_dir = "ml_models"
        
        try:
            with open(f"{models_dir}/vectorizer.pkl", "rb") as f:
                self.vectorizer = pickle.load(f)
            
            with open(f"{models_dir}/outcome_classifier.pkl", "rb") as f:
                self.outcome_classifier = pickle.load(f)
            
            with open(f"{models_dir}/case_clusterer.pkl", "rb") as f:
                self.case_clusterer = pickle.load(f)
            
            with open(f"{models_dir}/label_encoder.pkl", "rb") as f:
                self.label_encoder = pickle.load(f)
            
            self.is_trained = True
            return True
            
        except Exception as e:
            print(f"Error loading models: {e}")
            return False
