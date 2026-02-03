# Configuration file for Indian Legal Assistant AI

# Legal keywords categorized by domain
LEGAL_KEYWORDS = {
    'criminal': [
        'murder', 'theft', 'robbery', 'assault', 'rape', 'fraud', 'cheating',
        'bribery', 'corruption', 'dowry', 'domestic violence', 'harassment',
        'kidnapping', 'extortion', 'criminal intimidation', 'defamation',
        'forgery', 'counterfeiting', 'smuggling', 'drug trafficking'
    ],
    'civil': [
        'contract', 'breach', 'damages', 'compensation', 'negligence',
        'tort', 'defamation', 'nuisance', 'trespass', 'injunction',
        'specific performance', 'restitution', 'unjust enrichment'
    ],
    'property': [
        'property', 'real estate', 'land', 'house', 'apartment', 'sale',
        'purchase', 'mortgage', 'lease', 'rent', 'landlord', 'tenant',
        'eviction', 'possession', 'title', 'registration', 'stamp duty',
        'property tax', 'encroachment', 'easement', 'partition'
    ],
    'family': [
        'marriage', 'divorce', 'separation', 'maintenance', 'alimony',
        'custody', 'adoption', 'guardianship', 'inheritance', 'will',
        'succession', 'dowry', 'domestic violence', 'child support',
        'visitation rights', 'prenuptial agreement'
    ],
    'employment': [
        'employment', 'job', 'salary', 'wages', 'dismissal', 'termination',
        'retrenchment', 'layoff', 'resignation', 'notice period',
        'provident fund', 'gratuity', 'bonus', 'overtime', 'leave',
        'workplace harassment', 'discrimination', 'industrial dispute'
    ],
    'consumer': [
        'consumer', 'product', 'service', 'defective', 'warranty',
        'guarantee', 'refund', 'replacement', 'consumer forum',
        'unfair trade practice', 'misleading advertisement',
        'consumer complaint', 'product liability'
    ],
    'cyber': [
        'cyber crime', 'hacking', 'data theft', 'online fraud',
        'identity theft', 'phishing', 'cyberbullying', 'digital signature',
        'electronic commerce', 'data protection', 'privacy breach',
        'unauthorized access', 'computer virus', 'spam'
    ],
    'constitutional': [
        'fundamental rights', 'directive principles', 'constitutional',
        'writ petition', 'habeas corpus', 'mandamus', 'certiorari',
        'prohibition', 'quo warranto', 'public interest litigation',
        'judicial review', 'separation of powers'
    ],
    'tax': [
        'income tax', 'gst', 'service tax', 'customs duty', 'excise duty',
        'tax evasion', 'tax refund', 'tax assessment', 'tax appeal',
        'tax penalty', 'tax notice', 'advance tax', 'tds', 'tcs'
    ],
    'banking': [
        'bank', 'loan', 'credit', 'deposit', 'cheque', 'draft',
        'bank guarantee', 'letter of credit', 'foreclosure',
        'loan default', 'recovery', 'sarfaesi', 'debt recovery tribunal'
    ]
}

# Case type indicators
CASE_TYPES = {
    'criminal_indicators': [
        'fir', 'police', 'arrest', 'bail', 'investigation', 'charge sheet',
        'trial', 'conviction', 'acquittal', 'sentence', 'imprisonment',
        'fine', 'probation', 'parole', 'appeal', 'revision'
    ],
    'civil_indicators': [
        'suit', 'plaint', 'written statement', 'issues', 'trial',
        'decree', 'judgment', 'execution', 'appeal', 'revision',
        'injunction', 'damages', 'specific performance', 'declaration'
    ]
}

# Court hierarchy and jurisdiction
COURT_HIERARCHY = {
    'supreme_court': {
        'name': 'Supreme Court of India',
        'jurisdiction': 'Highest court, constitutional matters, appeals',
        'location': 'New Delhi'
    },
    'high_courts': {
        'name': 'High Courts',
        'jurisdiction': 'State level, constitutional matters, appeals, original jurisdiction',
        'count': 25
    },
    'district_courts': {
        'name': 'District Courts',
        'jurisdiction': 'District level, civil and criminal matters',
        'types': ['Sessions Court', 'District Judge Court']
    },
    'subordinate_courts': {
        'name': 'Subordinate Courts',
        'jurisdiction': 'Local level, specific matters',
        'types': ['Magistrate Courts', 'Civil Judge Courts', 'Family Courts']
    },
    'tribunals': {
        'name': 'Specialized Tribunals',
        'types': [
            'Consumer Forums',
            'Labour Courts',
            'Income Tax Appellate Tribunal',
            'National Green Tribunal',
            'Armed Forces Tribunal'
        ]
    }
}

# Legal procedures and timelines
LEGAL_PROCEDURES = {
    'fir_filing': {
        'time_limit': 'No specific time limit, but should be filed promptly',
        'procedure': [
            'Visit nearest police station',
            'Provide written complaint',
            'Get FIR copy',
            'Follow up on investigation'
        ]
    },
    'civil_suit': {
        'limitation_period': 'Generally 3 years from cause of action',
        'procedure': [
            'Draft plaint',
            'Pay court fees',
            'File in appropriate court',
            'Serve notice to defendant',
            'Attend hearings'
        ]
    },
    'consumer_complaint': {
        'time_limit': '2 years from cause of action',
        'procedure': [
            'File complaint in appropriate forum',
            'Pay nominal fees',
            'Attend hearings',
            'Get order'
        ]
    }
}

# Important legal contacts and resources
LEGAL_RESOURCES = {
    'helplines': {
        'women_helpline': '1091',
        'child_helpline': '1098',
        'senior_citizen_helpline': '14567',
        'cyber_crime_helpline': '155260',
        'consumer_helpline': '1915'
    },
    'legal_aid': {
        'national_legal_services_authority': 'https://nalsa.gov.in',
        'state_legal_services_authorities': 'Available in each state',
        'district_legal_services_committees': 'Available in each district'
    },
    'online_resources': [
        'Indian Kanoon (indiankanoon.org)',
        'Manupatra',
        'SCC Online',
        'Bar and Bench',
        'Live Law'
    ]
}

# Application settings
APP_CONFIG = {
    'app_name': 'Indian Legal Assistant AI',
    'version': '1.0.0',
    'author': 'Legal Tech Team',
    'description': 'AI-powered legal guidance for Indian law',
    'disclaimer': '''
    This AI assistant provides general information about Indian law for educational purposes only. 
    It is not a substitute for professional legal advice. Always consult with a qualified lawyer 
    for specific legal matters. The information provided may not be current or complete.
    '''
}

# OpenRouter API Configuration (GLM-4.5-air model)
OPENAI_CONFIG = {
    'api_key': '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',
    'model': 'z-ai/glm-4.5-air:free',
    'base_url': 'https://openrouter.ai/api/v1',
    'temperature': 0.6,
    'max_tokens': 400
}
