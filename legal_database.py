class LegalDatabase:
    """
    Database containing Indian laws, acts, and sections
    """
    
    def __init__(self):
        self.laws = {
            'criminal_law': {
                'Indian Penal Code (IPC) 1860': {
                    'description': 'Main criminal law of India / भारत का मुख्य आपराधिक कानून',
                    'keywords': ['theft', 'murder', 'assault', 'fraud', 'cheating', 'criminal', 'चोरी', 'हत्या', 'मारपीट', 'धोखाधड़ी', 'बलात्कार', 'अपहरण', 'रिश्वत', 'भ्रष्टाचार'],
                    'relevant_sections': [
                        'Section 302 - Murder / हत्या (सजा: मृत्युदंड या आजीवन कारावास) | जमानत: नहीं मिलती',
                        'Section 376 - Rape / बलात्कार (सजा: 7 साल से आजीवन कारावास) | जमानत: कठिन',
                        'Section 420 - Cheating / धोखाधड़ी (सजा: 7 साल तक कारावास + जुर्माना) | जमानत: मिल सकती है',
                        'Section 379 - Theft / चोरी (सजा: 3 साल तक कारावास + जुर्माना) | जमानत: आसानी से मिलती है',
                        'Section 380 - Theft in dwelling house / घर में चोरी (सजा: 7 साल तक कारावास) | जमानत: मिल सकती है',
                        'Section 323 - Voluntarily causing hurt / जानबूझकर चोट (सजा: 1 साल तक + जुर्माना) | जमानत: तुरंत मिलती है',
                        'Section 325 - Grievous hurt / गंभीर चोट (सजा: 7 साल तक कारावास) | जमानत: मिल सकती है',
                        'Section 506 - Criminal intimidation / आपराधिक धमकी (सजा: 2 साल तक कारावास) | जमानत: आसानी से मिलती है',
                        'Section 354 - Assault on woman / महिला पर हमला (सजा: 2 साल तक कारावास) | जमानत: कठिन',
                        'Section 354A - Sexual harassment / यौन उत्पीड़न (सजा: 3 साल तक कारावास) | जमानत: कठिन',
                        'Section 498A - Cruelty by husband / पति द्वारा क्रूरता (सजा: 3 साल तक कारावास) | जमानत: कठिन',
                        'Section 406 - Criminal breach of trust / विश्वासघात (सजा: 3 साल तक कारावास) | जमानत: मिल सकती है',
                        'Section 417 - Cheating / छल-कपट (सजा: 1 साल तक कारावास) | जमानत: आसानी से मिलती है',
                        'Section 504 - Intentional insult / जानबूझकर अपमान (सजा: 2 साल तक कारावास) | जमानत: तुरंत मिलती है',
                        'Section 509 - Word or gesture to insult woman / महिला का अपमान (सजा: 3 साल तक कारावास) | जमानत: कठिन',
                        'Section 363 - Kidnapping / अपहरण (सजा: 7 साल तक कारावास) | जमानत: कठिन',
                        'Section 366 - Kidnapping woman / महिला अपहरण (सजा: 10 साल तक कारावास) | जमानत: नहीं मिलती',
                        'Section 304B - Dowry death / दहेज हत्या (सजा: 7 साल से आजीवन कारावास) | जमानत: नहीं मिलती',
                        'Section 307 - Attempt to murder / हत्या का प्रयास (सजा: 10 साल तक कारावास) | जमानत: कठिन',
                        'Section 395 - Dacoity / डकैती (सजा: 10 साल से आजीवन कारावास) | जमानत: नहीं मिलती',
                        'Section 392 - Robbery / लूट (सजा: 10 साल तक कारावास) | जमानत: कठिन'
                    ]
                },
                'Code of Criminal Procedure (CrPC) 1973': {
                    'description': 'Procedural law for criminal cases',
                    'keywords': ['fir', 'arrest', 'bail', 'investigation', 'trial'],
                    'relevant_sections': [
                        'Section 154 - Information in cognizable cases',
                        'Section 161 - Examination of witnesses',
                        'Section 437 - Bail in non-bailable offenses',
                        'Section 482 - Inherent powers of High Court'
                    ]
                },
                'Protection of Women from Domestic Violence Act 2005': {
                    'description': 'Protection against domestic violence',
                    'keywords': ['domestic violence', 'harassment', 'dowry', 'women protection'],
                    'relevant_sections': [
                        'Section 3 - Definition of domestic violence',
                        'Section 12 - Protection orders',
                        'Section 18 - Residence orders',
                        'Section 20 - Monetary reliefs'
                    ]
                }
            },
            'civil_law': {
                'Indian Contract Act 1872': {
                    'description': 'Law governing contracts in India',
                    'keywords': ['contract', 'agreement', 'breach', 'damages', 'compensation'],
                    'relevant_sections': [
                        'Section 10 - What agreements are contracts',
                        'Section 73 - Compensation for loss or damage',
                        'Section 124 - Contract of indemnity',
                        'Section 148 - Bailment defined'
                    ]
                },
                'Transfer of Property Act 1882': {
                    'description': 'Law relating to transfer of property',
                    'keywords': ['property', 'sale', 'mortgage', 'lease', 'gift'],
                    'relevant_sections': [
                        'Section 5 - Transfer of property defined',
                        'Section 54 - Sale defined',
                        'Section 105 - Lease defined',
                        'Section 122 - Gift defined'
                    ]
                },
                'Rent Control Acts (State-wise)': {
                    'description': 'Laws governing landlord-tenant relationships',
                    'keywords': ['rent', 'landlord', 'tenant', 'eviction', 'deposit'],
                    'relevant_sections': [
                        'Fair rent determination',
                        'Security deposit regulations',
                        'Eviction procedures',
                        'Tenant rights and obligations'
                    ]
                }
            },
            'labor_law': {
                'Industrial Disputes Act 1947': {
                    'description': 'Law for industrial relations and disputes',
                    'keywords': ['employment', 'dismissal', 'retrenchment', 'strike', 'lockout'],
                    'relevant_sections': [
                        'Section 25F - Conditions precedent to retrenchment',
                        'Section 25G - Procedure for retrenchment',
                        'Section 2A - Unfair labour practice'
                    ]
                },
                'Payment of Wages Act 1936': {
                    'description': 'Law ensuring timely payment of wages',
                    'keywords': ['wages', 'salary', 'payment', 'deduction'],
                    'relevant_sections': [
                        'Section 5 - Fixation of wage periods',
                        'Section 7 - Deductions from wages',
                        'Section 15 - Penalties'
                    ]
                },
                'Employees Provident Fund Act 1952': {
                    'description': 'Social security for employees',
                    'keywords': ['pf', 'provident fund', 'pension', 'gratuity'],
                    'relevant_sections': [
                        'Section 7A - Employees pension scheme',
                        'Section 14 - Penalties'
                    ]
                }
            },
            'consumer_law': {
                'Consumer Protection Act 2019': {
                    'description': 'Protection of consumer rights',
                    'keywords': ['consumer', 'defective', 'service', 'complaint', 'refund'],
                    'relevant_sections': [
                        'Section 2(7) - Consumer defined',
                        'Section 35 - Jurisdiction of District Commission',
                        'Section 84 - Unfair trade practices'
                    ]
                }
            },
            'family_law': {
                'Hindu Marriage Act 1955': {
                    'description': 'Marriage and divorce laws for Hindus',
                    'keywords': ['marriage', 'divorce', 'maintenance', 'custody', 'hindu'],
                    'relevant_sections': [
                        'Section 13 - Divorce',
                        'Section 24 - Maintenance pendente lite',
                        'Section 25 - Permanent alimony'
                    ]
                },
                'Muslim Personal Law (Shariat) Application Act 1937': {
                    'description': 'Personal law for Muslims',
                    'keywords': ['muslim', 'nikah', 'talaq', 'mehr', 'inheritance'],
                    'relevant_sections': [
                        'Marriage (Nikah)',
                        'Divorce (Talaq)',
                        'Maintenance (Nafaqah)',
                        'Inheritance'
                    ]
                },
                'Indian Succession Act 1925': {
                    'description': 'Law of succession and inheritance',
                    'keywords': ['will', 'inheritance', 'succession', 'probate'],
                    'relevant_sections': [
                        'Section 57 - Will defined',
                        'Section 213 - Probate',
                        'Section 372 - Letters of administration'
                    ]
                }
            },
            'constitutional_law': {
                'Constitution of India 1950': {
                    'description': 'Supreme law of India',
                    'keywords': ['fundamental rights', 'directive principles', 'constitutional'],
                    'relevant_sections': [
                        'Article 14 - Right to equality',
                        'Article 19 - Freedom of speech',
                        'Article 21 - Right to life',
                        'Article 32 - Right to constitutional remedies'
                    ]
                }
            },
            'cyber_law': {
                'Information Technology Act 2000': {
                    'description': 'Law relating to cyber crimes and electronic commerce',
                    'keywords': ['cyber', 'hacking', 'data theft', 'online fraud', 'digital'],
                    'relevant_sections': [
                        'Section 43 - Penalty for damage to computer',
                        'Section 66 - Computer related offenses',
                        'Section 67 - Publishing obscene information',
                        'Section 72 - Breach of confidentiality'
                    ]
                }
            }
        }
    
    def get_all_laws(self):
        """Return all laws in the database"""
        return self.laws
    
    def get_laws_by_category(self, category: str):
        """Get laws by specific category"""
        return self.laws.get(category, {})
    
    def search_laws(self, keyword: str):
        """Search for laws containing specific keywords"""
        results = []
        keyword = keyword.lower()
        
        for category, laws in self.laws.items():
            for law_name, law_info in laws.items():
                if (keyword in law_name.lower() or 
                    keyword in law_info['description'].lower() or
                    any(keyword in kw.lower() for kw in law_info['keywords'])):
                    results.append({
                        'category': category,
                        'name': law_name,
                        'description': law_info['description'],
                        'sections': law_info['relevant_sections']
                    })
        
        return results
    
    def get_law_details(self, law_name: str):
        """Get detailed information about a specific law"""
        for category, laws in self.laws.items():
            if law_name in laws:
                return {
                    'category': category,
                    'name': law_name,
                    **laws[law_name]
                }
        return None
