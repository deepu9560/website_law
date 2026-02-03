import re
import csv
import os
from typing import Dict, List, Tuple
from legal_database import LegalDatabase
from config import LEGAL_KEYWORDS, CASE_TYPES

# Try to import PyPDF2 for PDF reading
try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("⚠️ PyPDF2 not available. PDF files will not be loaded.")

# Try to import pandas for Excel file reading
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    print("⚠️ Pandas not available. BSA Excel file will not be loaded.")

# Import ML predictor
try:
    from ml_predictor import LegalMLPredictor
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False
    print("ML Predictor not available. Install required packages: pip install scikit-learn pandas numpy")

# Import OpenAI for ChatGPT integration
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("OpenAI not available. Install: pip install openai")

# Import OpenAI config
try:
    from config import OPENAI_CONFIG
except ImportError:
    OPENAI_CONFIG = {
        'api_key': '',
        'model': 'gpt-4o-mini',
        'temperature': 0.7,
        'max_tokens': 1000
    }

class LegalAssistant:
    def __init__(self, openai_api_key: str = None, fast_mode: bool = False):
        self.legal_db = LegalDatabase()
        self.keywords = LEGAL_KEYWORDS
        self.case_types = CASE_TYPES
        # Fast mode cuts down on token sizes and extra API calls for quicker responses
        self.fast_mode = fast_mode
        
        # Disable ChatGPT - using local dataset only for faster analysis
        self.openai_api_key = ''
        self.chatgpt_enabled = False
        self.model = OPENAI_CONFIG.get('model', 'gpt-4o-mini')
        self.temperature = OPENAI_CONFIG.get('temperature', 0.7)
        self.max_tokens = OPENAI_CONFIG.get('max_tokens', 1000)
        print("✅ Using local dataset only - ChatGPT disabled for faster analysis")
        self._bns_keyword_map, self._all_bns_sections = self._load_bns_sections_csv()
        self._contract_keyword_map = self._load_contract_act_csv()
        # Load new datasets with Punishment column - BNS, BSA, BNSS combined
        try:
            self._bns_ritik_sections = self._load_bns_ritik_dataset()
        except Exception as e:
            print(f"⚠️ Error loading BNS Ritik dataset: {e}")
            self._bns_ritik_sections = []
        try:
            self._bnss_sections = self._load_bnss_dataset()
        except Exception as e:
            print(f"⚠️ Error loading BNSS dataset: {e}")
            self._bnss_sections = []
        try:
            self._bsa_sections = self._load_bsa_dataset()
        except Exception as e:
            print(f"⚠️ Error loading BSA dataset: {e}")
            self._bsa_sections = []
        # Combine all BNS/BSA/BNSS sections for unified search
        self._all_bns_combined = self._bns_ritik_sections + self._bnss_sections + self._bsa_sections
        print(f"✅ Combined {len(self._bns_ritik_sections)} BNS + {len(self._bnss_sections)} BNSS + {len(self._bsa_sections)} BSA = {len(self._all_bns_combined)} total sections")
        
        try:
            self._income_tax_sections = self._load_income_tax_dataset()
        except Exception as e:
            print(f"⚠️ Error loading Income Tax dataset: {e}")
            self._income_tax_sections = []
        try:
            self._cpc_sections = self._load_cpc_dataset()
        except Exception as e:
            print(f"⚠️ Error loading CPC dataset: {e}")
            self._cpc_sections = []
        
        # Load sections from PDFs (BNS and CrPC)
        try:
            self._bns_pdf_sections = self._load_bns_from_pdf()
        except Exception as e:
            print(f"⚠️ Error loading BNS PDF: {e}")
            self._bns_pdf_sections = []
        
        try:
            self._crpc_pdf_sections = self._load_crpc_from_pdf()
        except Exception as e:
            print(f"⚠️ Error loading CrPC PDF: {e}")
            self._crpc_pdf_sections = []
        
        # Combine PDF sections with existing datasets
        if self._bns_pdf_sections:
            self._all_bns_combined.extend(self._bns_pdf_sections)
            print(f"✅ Added {len(self._bns_pdf_sections)} BNS sections from PDF")

        # Initialize ML predictor if available
        if ML_AVAILABLE:
            try:
                self.ml_predictor = LegalMLPredictor()
                self.ml_enabled = True
                print("✅ ML Predictor initialized successfully")
            except Exception as e:
                self.ml_enabled = False
                print(f"⚠️ ML Predictor initialization failed: {e}")
        else:
            self.ml_enabled = False
            print("⚠️ ML features not available")
    
    def analyze_legal_issue(self, user_query: str) -> Dict:
        """
        Main function to analyze a legal issue and provide comprehensive guidance
        """
        # Detect language
        is_hindi = self._detect_hindi(user_query)

        # Clean and preprocess the query
        cleaned_query = self._preprocess_query(user_query)

        # Identify relevant laws and sections
        relevant_laws = self._identify_relevant_laws(cleaned_query)

        # Determine case type (civil/criminal)
        case_type = self._determine_case_type(cleaned_query)

        # Extract key legal concepts
        legal_concepts = self._extract_legal_concepts(cleaned_query)

        # Generate ML predictions if available
        ml_prediction = None
        if self.ml_enabled:
            try:
                case_details = {
                    'case_type': case_type,
                    'legal_concepts': legal_concepts,
                    'applicable_laws': relevant_laws
                }
                ml_prediction = self.ml_predictor.predict_case_outcome(user_query, case_details)
            except Exception as e:
                print(f"ML prediction failed: {e}")
                ml_prediction = None

        # Detect BNS/Contract/IT sections
        bns_sections = self._identify_bns_sections(cleaned_query)

        # Generate analysis with language support and ML predictions
        # Using local dataset only - no ChatGPT API calls for faster analysis
        if False:  # ChatGPT disabled - using local dataset
            try:
                # Always prioritize summary; keep responses light in fast mode
                chatgpt_summary = self._get_chatgpt_summary(user_query, case_type, is_hindi)
                chatgpt_rights = None
                chatgpt_consequences = None
                chatgpt_actions = None

                if not self.fast_mode:
                    chatgpt_rights = self._get_chatgpt_rights(user_query, legal_concepts, relevant_laws, is_hindi)
                    chatgpt_consequences = self._get_chatgpt_consequences(user_query, legal_concepts, case_type, is_hindi)
                # Actions kept even in fast mode but with lower token limits
                chatgpt_actions = self._get_chatgpt_actions(user_query, legal_concepts, case_type, relevant_laws, is_hindi)
                
                # Enhance BNS sections; limit to 1 when in fast mode to save API calls
                if bns_sections:
                    sections_to_enhance = bns_sections[:1] if self.fast_mode else bns_sections[:3]
                    self._enhance_bns_sections_with_chatgpt(sections_to_enhance, is_hindi)
                
                analysis = {
                    'summary': chatgpt_summary if chatgpt_summary else self._generate_summary(user_query),
                    'applicable_laws': relevant_laws,
                    'rights': chatgpt_rights if chatgpt_rights else self._identify_rights(legal_concepts, relevant_laws, is_hindi),
                    'consequences': chatgpt_consequences if chatgpt_consequences else self._analyze_consequences(legal_concepts, case_type, is_hindi),
                    'suggested_actions': chatgpt_actions if chatgpt_actions else self._suggest_actions(legal_concepts, case_type, relevant_laws, is_hindi),
                    'case_type': self._translate_case_type(case_type, is_hindi),
                    'legal_concepts': legal_concepts,
                    'is_hindi': is_hindi,
                    'ipc_sections': bns_sections,  # Keep key as 'ipc_sections' for backward compatibility
                    'ml_prediction': ml_prediction,
                    'ml_enabled': self.ml_enabled,
                    'chatgpt_enabled': True
                }
            except Exception as e:
                print(f"ChatGPT API error: {e}, using fallback responses")
                analysis = {
                    'summary': self._generate_summary(user_query),
                    'applicable_laws': relevant_laws,
                    'rights': self._identify_rights(legal_concepts, relevant_laws, is_hindi),
                    'consequences': self._analyze_consequences(legal_concepts, case_type, is_hindi),
                    'suggested_actions': self._suggest_actions(legal_concepts, case_type, relevant_laws, is_hindi),
                    'case_type': self._translate_case_type(case_type, is_hindi),
                    'legal_concepts': legal_concepts,
                    'is_hindi': is_hindi,
                    'ipc_sections': bns_sections,
                    'ml_prediction': ml_prediction,
                    'ml_enabled': self.ml_enabled,
                    'chatgpt_enabled': False
                }
        else:
            analysis = {
                'summary': self._generate_summary(user_query),
                'applicable_laws': relevant_laws,
                'rights': self._identify_rights(legal_concepts, relevant_laws, is_hindi),
                'consequences': self._analyze_consequences(legal_concepts, case_type, is_hindi),
                'suggested_actions': self._suggest_actions(legal_concepts, case_type, relevant_laws, is_hindi),
                'case_type': self._translate_case_type(case_type, is_hindi),
                'legal_concepts': legal_concepts,
                'is_hindi': is_hindi,
                'ipc_sections': bns_sections,  # Keep key as 'ipc_sections' for backward compatibility
                'ml_prediction': ml_prediction,
                'ml_enabled': self.ml_enabled,
                'chatgpt_enabled': False
            }

        return analysis

    def _detect_hindi(self, query: str) -> bool:
        """Detect if the query contains Hindi text"""
        hindi_chars = re.findall(r'[\u0900-\u097F]', query)
        return len(hindi_chars) > 5  # If more than 5 Hindi characters, consider it Hindi

    def _translate_case_type(self, case_type: str, is_hindi: bool) -> str:
        """Translate case type to Hindi if needed"""
        if not is_hindi:
            return case_type

        translations = {
            'Criminal': 'आपराधिक (Criminal)',
            'Civil': 'दीवानी (Civil)',
            'Civil/Criminal (Mixed)': 'दीवानी/आपराधिक (मिश्रित)'
        }
        return translations.get(case_type, case_type)

    def _load_bns_sections_csv(self):
        """Load BNS (Bharatiya Nyaya Sanhita) sections from CSV and create a keyword-to-section mapping."""
        bns_map = {}
        all_sections = []  # Store all sections for full-text search
        csv_path = os.path.join(os.path.dirname(__file__), 'bns_sections.csv')
        if not os.path.exists(csv_path):
            print(f"BNS CSV not found at {csv_path}")
            return bns_map, all_sections
        
        seen_sections = set()
        with open(csv_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                section_name = row.get('Section _name', '').strip()  # Note: space in column name
                section_num = row.get('Section', '').strip()
                description = row.get('Description', '').strip()
                chapter_name = row.get('Chapter_name', '').strip()
                
                # Skip if essential fields are missing
                if not section_num or not section_name:
                    continue
                
                # Create section object
                bns_section = {
                    'section': f'Section {section_num}',
                    'title': section_name if section_name else 'Untitled Section',
                    'punishment': 'N/A',  # BNS CSV doesn't have punishment column
                    'bail': 'N/A',  # BNS CSV doesn't have bail column
                    'description': description if description else 'No description available',
                    'fir_type': 'Cognizable',  # Default assumption
                    'law_name': 'Bharatiya Nyaya Sanhita (BNS) 2023',
                    'chapter': chapter_name if chapter_name else 'Unknown',
                    'section_num': section_num  # Keep original for sorting
                }
                
                # Store in all sections list (avoid duplicates)
                sec_id = section_num
                if sec_id not in seen_sections:
                    all_sections.append(bns_section)
                    seen_sections.add(sec_id)
                
                # Create keywords from section name and description
                search_text = f"{section_name} {description}".lower()
                keywords = set(re.findall(r'\b\w+\b', search_text))
                
                for kw in keywords:
                    if kw and len(kw) > 2:  # Ignore very short words
                        bns_map.setdefault(kw, []).append(bns_section)
        
        print(f"✅ Loaded {len(all_sections)} unique BNS sections with {len(bns_map)} keyword mappings")
        return bns_map, all_sections

    def _load_contract_act_csv(self):
        """Load Indian Contract Act sections from CSV and create a keyword-to-section mapping."""
        contract_map = {}
        csv_path = os.path.join(os.path.dirname(__file__), 'indian_contract_act_sections (1).csv')
        if not os.path.exists(csv_path):
            print(f"Contract Act CSV not found at {csv_path}")
            return contract_map
        with open(csv_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                section_number = row.get('Section Number', '')
                section_title = row.get('Section Title', '')
                description = row.get('Description', '')
                chapter_title = row.get('Chapter Title', '')
                # Use all unique words in section title and description as keywords
                keywords = set(re.findall(r'\b\w+\b', (section_title + ' ' + description).lower()))
                for kw in keywords:
                    if kw and len(kw) > 2:
                        contract_section = {
                            'section': f'Section {section_number}',
                            'title': section_title,
                            'punishment': 'N/A',
                            'bail': 'N/A',
                            'description': description,
                            'fir_type': chapter_title or 'N/A',
                            'law_name': 'Indian Contract Act',
                        }
                        contract_map.setdefault(kw, []).append(contract_section)
        return contract_map

    def _load_bns_ritik_dataset(self):
        """Load BNS dataset by Ritik with Punishment column."""
        all_sections = []
        csv_path = os.path.join(os.path.dirname(__file__), 'bns dataset  by ritik.csv')
        if not os.path.exists(csv_path):
            print(f"BNS Ritik CSV not found at {csv_path}")
            return all_sections
        
        seen_sections = set()
        try:
            with open(csv_path, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    section_num = row.get('Section', '').strip()
                    description = row.get('Description', '').strip()
                    offense = row.get('Offense', '').strip()
                    punishment = row.get('Punishment', '').strip()
                    
                    if not section_num:
                        continue
                    
                    bns_section = {
                        'section': f'Section {section_num}',
                        'title': offense if offense else description[:50] if description else 'Untitled Section',
                        'punishment': punishment if punishment else 'N/A',
                        'bail': 'N/A',  # Not in this dataset
                        'description': description if description else 'No description available',
                        'fir_type': 'Cognizable',  # Default assumption
                        'law_name': 'Bharatiya Nyaya Sanhita (BNS) 2023',
                        'chapter': 'General',
                        'section_num': section_num,
                        'offense': offense
                    }
                    
                    sec_id = f'BNS_RITIK_{section_num}'
                    if sec_id not in seen_sections:
                        all_sections.append(bns_section)
                        seen_sections.add(sec_id)
        except Exception as e:
            print(f"⚠️ Error reading BNS Ritik CSV: {e}")
            return all_sections
        
        print(f"✅ Loaded {len(all_sections)} BNS sections from Ritik dataset with Punishment info")
        return all_sections

    def _load_income_tax_dataset(self):
        """Load Income Tax Act dataset with Punishment column."""
        all_sections = []
        csv_path = os.path.join(os.path.dirname(__file__), 'income tax act dataset.csv')
        if not os.path.exists(csv_path):
            print(f"Income Tax CSV not found at {csv_path}")
            return all_sections
        
        seen_sections = set()
        try:
            with open(csv_path, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    section_num = row.get('Section', '').strip().rstrip(',')
                    description = row.get('Description', '').strip()
                    offense = row.get('Offense', '').strip()
                    punishment = row.get('Punishment', '').strip()
                    
                    if not section_num:
                        continue
                    
                    income_tax_section = {
                        'section': f'Section {section_num}',
                        'title': offense if offense else description[:50] if description else 'Untitled Section',
                        'punishment': punishment if punishment else 'N/A',
                        'bail': 'N/A',
                        'description': description if description else 'No description available',
                        'fir_type': 'Non-Cognizable',
                        'law_name': 'Income Tax Act, 1961',
                        'chapter': 'Income Tax',
                        'section_num': section_num,
                        'offense': offense
                    }
                    
                    sec_id = f'IT_{section_num}'
                    if sec_id not in seen_sections:
                        all_sections.append(income_tax_section)
                        seen_sections.add(sec_id)
        except Exception as e:
            print(f"⚠️ Error reading Income Tax CSV: {e}")
            return all_sections
        
        print(f"✅ Loaded {len(all_sections)} Income Tax Act sections with Punishment info")
        return all_sections

    def _load_cpc_dataset(self):
        """Load CPC (Code of Civil Procedure) dataset with Punishment column."""
        all_sections = []
        csv_path = os.path.join(os.path.dirname(__file__), 'CPC dataset by Ritik.csv')
        if not os.path.exists(csv_path):
            print(f"CPC CSV not found at {csv_path}")
            return all_sections
        
        seen_sections = set()
        try:
            with open(csv_path, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    section_num = row.get('Section', '').strip()
                    description = row.get('Description', '').strip()
                    offense = row.get('Offense', '').strip()
                    punishment = row.get('Punishment', '').strip()
                    
                    if not section_num:
                        continue
                    
                    cpc_section = {
                        'section': f'Section {section_num}',
                        'title': offense if offense else description[:50] if description else 'Untitled Section',
                        'punishment': punishment if punishment else 'N/A',
                        'bail': 'N/A',
                        'description': description if description else 'No description available',
                        'fir_type': 'Non-Cognizable',
                        'law_name': 'Code of Civil Procedure (CPC), 1908',
                        'chapter': 'Civil Procedure',
                        'section_num': section_num,
                        'offense': offense
                    }
                    
                    sec_id = f'CPC_{section_num}'
                    if sec_id not in seen_sections:
                        all_sections.append(cpc_section)
                        seen_sections.add(sec_id)
        except Exception as e:
            print(f"⚠️ Error reading CPC CSV: {e}")
            return all_sections
        
        print(f"✅ Loaded {len(all_sections)} CPC sections with Punishment info")
        return all_sections

    def _load_bnss_dataset(self):
        """Load BNSS (Bharatiya Nagarik Suraksha Sanhita) dataset with Punishment column."""
        all_sections = []
        csv_path = os.path.join(os.path.dirname(__file__), 'BNSS data set.csv')
        if not os.path.exists(csv_path):
            print(f"BNSS CSV not found at {csv_path}")
            return all_sections
        
        seen_sections = set()
        try:
            with open(csv_path, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    section_num = row.get('Section', '').strip()
                    description = row.get('Description', '').strip()
                    offense = row.get('Offense', '').strip()
                    punishment = row.get('Punishment', '').strip()
                    
                    if not section_num:
                        continue
                    
                    bnss_section = {
                        'section': f'Section {section_num}',
                        'title': offense if offense else description[:50] if description else 'Untitled Section',
                        'punishment': punishment if punishment else 'N/A',
                        'bail': 'N/A',
                        'description': description if description else 'No description available',
                        'fir_type': 'Cognizable',
                        'law_name': 'Bharatiya Nagarik Suraksha Sanhita (BNSS) 2023',
                        'chapter': 'General',
                        'section_num': section_num,
                        'offense': offense
                    }
                    
                    sec_id = f'BNSS_{section_num}'
                    if sec_id not in seen_sections:
                        all_sections.append(bnss_section)
                        seen_sections.add(sec_id)
        except Exception as e:
            print(f"⚠️ Error reading BNSS CSV: {e}")
            return all_sections
        
        print(f"✅ Loaded {len(all_sections)} BNSS sections with Punishment info")
        return all_sections

    def _load_bsa_dataset(self):
        """Load BSA (Bharatiya Sakshya Adhiniyam) dataset from Excel file with Punishment column."""
        all_sections = []
        if not PANDAS_AVAILABLE:
            print("⚠️ Pandas not available. Cannot load BSA Excel file.")
            return all_sections
        
        excel_path = os.path.join(os.path.dirname(__file__), 'BSA dataset.xlsx')
        if not os.path.exists(excel_path):
            print(f"BSA Excel file not found at {excel_path}")
            return all_sections
        
        seen_sections = set()
        try:
            # Read Excel file
            df = pd.read_excel(excel_path)
            
            # Try different possible column names
            section_col = None
            desc_col = None
            offense_col = None
            punishment_col = None
            
            for col in df.columns:
                col_lower = str(col).lower().strip()
                if 'section' in col_lower:
                    section_col = col
                elif 'description' in col_lower or 'desc' in col_lower:
                    desc_col = col
                elif 'offense' in col_lower or 'offence' in col_lower:
                    offense_col = col
                elif 'punishment' in col_lower or 'punish' in col_lower:
                    punishment_col = col
            
            # If columns not found, use first few columns as fallback
            if not section_col and len(df.columns) > 0:
                section_col = df.columns[0]
            if not desc_col and len(df.columns) > 1:
                desc_col = df.columns[1]
            if not offense_col and len(df.columns) > 2:
                offense_col = df.columns[2]
            if not punishment_col and len(df.columns) > 3:
                punishment_col = df.columns[3]
            
            for _, row in df.iterrows():
                section_num = str(row.get(section_col, '')).strip() if section_col else ''
                description = str(row.get(desc_col, '')).strip() if desc_col else ''
                offense = str(row.get(offense_col, '')).strip() if offense_col else ''
                punishment = str(row.get(punishment_col, '')).strip() if punishment_col else ''
                
                if not section_num or section_num.lower() in ['nan', 'none', '']:
                    continue
                
                bsa_section = {
                    'section': f'Section {section_num}',
                    'title': offense if offense else description[:50] if description else 'Untitled Section',
                    'punishment': punishment if punishment else 'N/A',
                    'bail': 'N/A',
                    'description': description if description else 'No description available',
                    'fir_type': 'Cognizable',
                    'law_name': 'Bharatiya Sakshya Adhiniyam (BSA) 2023',
                    'chapter': 'General',
                    'section_num': section_num,
                    'offense': offense
                }
                
                sec_id = f'BSA_{section_num}'
                if sec_id not in seen_sections:
                    all_sections.append(bsa_section)
                    seen_sections.add(sec_id)
        except Exception as e:
            print(f"⚠️ Error reading BSA Excel file: {e}")
            return all_sections
        
        print(f"✅ Loaded {len(all_sections)} BSA sections with Punishment info")
        return all_sections

    def _load_bns_from_pdf(self):
        """Load BNS sections from PDF file with punishment information."""
        all_sections = []
        if not PDF_AVAILABLE:
            print("⚠️ PyPDF2 not available. Cannot load BNS PDF.")
            return all_sections
        
        pdf_path = os.path.join(os.path.dirname(__file__), '250883_english_01042024 bns.pdf')
        if not os.path.exists(pdf_path):
            print(f"BNS PDF not found at {pdf_path}")
            return all_sections
        
        seen_sections = set()
        try:
            with open(pdf_path, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                full_text = ""
                
                # Extract text from all pages - preserve exact formatting
                for page_num, page in enumerate(pdf_reader.pages):
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            full_text += page_text + "\n"
                    except Exception as e:
                        print(f"⚠️ Error reading page {page_num + 1}: {e}")
                        continue
                
                # Parse sections - extract exact text as written in bare act
                # Match section patterns: "Section 1", "1.", "1)", "1—", etc.
                # Use regex to find all sections with their content
                section_pattern = r'(?:Section\s+)?(\d+)[\.\)—\-]\s*(.+?)(?=(?:Section\s+)?\d+[\.\)—\-]|$)'
                
                # Find all section matches
                matches = list(re.finditer(section_pattern, full_text, re.MULTILINE | re.DOTALL))
                
                for i, match in enumerate(matches):
                    section_num = match.group(1).strip()
                    section_content = match.group(2).strip()
                    
                    if not section_num.isdigit() or not section_content:
                        continue
                    
                    # Get the exact text for this section (until next section starts)
                    if i + 1 < len(matches):
                        next_match = matches[i + 1]
                        section_start = match.end()
                        section_end = next_match.start()
                        exact_text = full_text[section_start:section_end].strip()
                    else:
                        # Last section - get everything after this match
                        section_start = match.end()
                        exact_text = full_text[section_start:].strip()
                    
                    # Clean up the text but preserve original formatting
                    # Remove extra whitespace but keep line breaks
                    lines = exact_text.split('\n')
                    cleaned_lines = []
                    for line in lines:
                        cleaned_line = line.strip()
                        if cleaned_line:  # Keep non-empty lines
                            cleaned_lines.append(cleaned_line)
                        elif cleaned_lines:  # Preserve paragraph breaks
                            cleaned_lines.append('')
                    
                    # Join with newlines to preserve original structure
                    full_description = '\n'.join(cleaned_lines).strip()
                    
                    if not full_description:
                        # Fallback to section_content if exact_text is empty
                        full_description = section_content
                    
                    # Extract punishment separately if present (but keep in description too)
                    punishment_text = "N/A"
                    
                    # Look for punishment patterns
                    punishment_patterns = [
                        r'Punishment[:\s]*—?\s*(.+?)(?=\n\n|\nSection|\n\d+[\.\)]|$)',
                        r'shall be punished[:\s]*—?\s*(.+?)(?=\n\n|\nSection|\n\d+[\.\)]|$)',
                        r'punished with[:\s]*—?\s*(.+?)(?=\n\n|\nSection|\n\d+[\.\)]|$)',
                    ]
                    
                    for pattern in punishment_patterns:
                        punishment_match = re.search(pattern, full_description, re.IGNORECASE | re.DOTALL)
                        if punishment_match:
                            punishment_text = punishment_match.group(1).strip()
                            # Clean up punishment text
                            punishment_text = re.sub(r'\s+', ' ', punishment_text)  # Normalize spaces
                            break
                    
                    # Extract title (first meaningful sentence)
                    title_lines = full_description.split('\n')
                    title = ""
                    for line in title_lines[:3]:  # Check first 3 lines
                        line = line.strip()
                        if line and len(line) > 10:  # Meaningful line
                            # Take first sentence or first 100 chars
                            if '.' in line:
                                title = line.split('.')[0].strip()
                            else:
                                title = line[:100]
                            break
                    
                    if not title:
                        title = full_description[:100] if len(full_description) > 100 else full_description
                    
                    if len(title) > 120:
                        title = title[:120] + "..."
                    
                    # Extract offense from title
                    offense = title[:60] if len(title) > 60 else title
                    
                    # Determine bail status from description
                    bail_info = "N/A"
                    if re.search(r'\bnon.?bailable\b', full_description, re.IGNORECASE):
                        bail_info = "Non-bailable offense"
                    elif re.search(r'\bbailable\b', full_description, re.IGNORECASE):
                        bail_info = "Bailable offense"
                    
                    sec_id = f'BNS_PDF_{section_num}'
                    if sec_id not in seen_sections:
                        all_sections.append({
                            'section': f'Section {section_num}',
                            'title': title,
                            'punishment': punishment_text if punishment_text != "N/A" else "See description for details",
                            'bail': bail_info,
                            'description': full_description,  # Exact text from bare act PDF
                            'fir_type': 'Cognizable',
                            'law_name': 'Bharatiya Nyaya Sanhita (BNS) 2023',
                            'chapter': 'General',
                            'section_num': section_num,
                            'offense': offense
                        })
                        seen_sections.add(sec_id)
        
        except Exception as e:
            print(f"⚠️ Error reading BNS PDF: {e}")
            return all_sections
        
        print(f"✅ Loaded {len(all_sections)} BNS sections from PDF with punishment info")
        return all_sections

    def _load_crpc_from_pdf(self):
        """Load CrPC (Code of Criminal Procedure) sections from PDF file."""
        all_sections = []
        if not PDF_AVAILABLE:
            print("⚠️ PyPDF2 not available. Cannot load CrPC PDF.")
            return all_sections
        
        pdf_path = os.path.join(os.path.dirname(__file__), 'the_code_of_criminal_procedure,_1973.pdf')
        if not os.path.exists(pdf_path):
            print(f"CrPC PDF not found at {pdf_path}")
            return all_sections
        
        seen_sections = set()
        try:
            with open(pdf_path, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                full_text = ""
                
                # Extract text from all pages
                for page_num, page in enumerate(pdf_reader.pages):
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            full_text += page_text + "\n"
                    except Exception as e:
                        print(f"⚠️ Error reading page {page_num + 1}: {e}")
                        continue
                
                # Parse sections from PDF text - preserve original formatting
                lines = full_text.split('\n')
                current_section = None
                current_content = []
                section_started = False
                
                for line in lines:
                    line = line.strip()
                    if not line:
                        if section_started:
                            current_content.append('')  # Preserve paragraph breaks
                        continue
                    
                    # Check if this line starts a new section
                    section_match = re.match(r'(?:Section\s+)?(\d+)[\.\)—\-]\s*(.+)', line)
                    if section_match:
                        section_num = section_match.group(1).strip()
                        rest_of_line = section_match.group(2).strip()
                        
                        # Save previous section if exists
                        if current_section and current_content:
                            full_description = '\n'.join(current_content).strip()
                            
                            if full_description:
                                # Extract title (first sentence)
                                title = full_description.split('.')[0].strip() if '.' in full_description else full_description[:100]
                                if len(title) > 120:
                                    title = title[:120] + "..."
                                
                                offense = title[:60] if len(title) > 60 else title
                                
                                sec_id = f'CrPC_PDF_{current_section}'
                                if sec_id not in seen_sections:
                                    all_sections.append({
                                        'section': f'Section {current_section}',
                                        'title': title,
                                        'punishment': 'N/A',  # CrPC is procedural, not punitive
                                        'bail': 'N/A',
                                        'description': full_description,  # Original PDF text preserved
                                        'fir_type': 'N/A',
                                        'law_name': 'Code of Criminal Procedure (CrPC), 1973',
                                        'chapter': 'General',
                                        'section_num': current_section,
                                        'offense': offense
                                    })
                                    seen_sections.add(sec_id)
                        
                        # Start new section
                        current_section = section_num
                        current_content = [rest_of_line] if rest_of_line else []
                        section_started = True
                    elif current_section:
                        # Continue adding to current section
                        current_content.append(line)
                        section_started = True
                
                # Save last section
                if current_section and current_content:
                    full_description = '\n'.join(current_content).strip()
                    
                    if full_description:
                        title = full_description.split('.')[0].strip() if '.' in full_description else full_description[:100]
                        if len(title) > 120:
                            title = title[:120] + "..."
                        
                        offense = title[:60] if len(title) > 60 else title
                        
                        sec_id = f'CrPC_PDF_{current_section}'
                        if sec_id not in seen_sections:
                            all_sections.append({
                                'section': f'Section {current_section}',
                                'title': title,
                                'punishment': 'N/A',
                                'bail': 'N/A',
                                'description': full_description,  # Original PDF text
                                'fir_type': 'N/A',
                                'law_name': 'Code of Criminal Procedure (CrPC), 1973',
                                'chapter': 'General',
                                'section_num': current_section,
                                'offense': offense
                            })
                            seen_sections.add(sec_id)
        
        except Exception as e:
            print(f"⚠️ Error reading CrPC PDF: {e}")
            return all_sections
        
        print(f"✅ Loaded {len(all_sections)} CrPC sections from PDF")
        return all_sections

    def _get_synonyms(self, word: str) -> List[str]:
        """Get synonyms and related terms for better matching."""
        synonym_dict = {
            'murder': ['murder', 'killing', 'homicide', 'kill', 'killed', 'death', 'dead', 'manslaughter', 'assassination'],
            'theft': ['theft', 'steal', 'stolen', 'robbery', 'rob', 'burglary', 'larceny', 'pilferage', 'embezzlement'],
            'fraud': ['fraud', 'cheat', 'cheating', 'scam', 'deception', 'deceive', 'defraud', 'swindle'],
            'assault': ['assault', 'attack', 'battery', 'violence', 'violent', 'beat', 'beating', 'hurt', 'injure'],
            'rape': ['rape', 'sexual', 'assault', 'molestation', 'molest', 'abuse'],
            'kidnap': ['kidnap', 'kidnapping', 'abduction', 'abduct', 'kidnapped'],
            'threat': ['threat', 'threaten', 'intimidation', 'intimidate', 'blackmail', 'extort'],
            'property': ['property', 'land', 'estate', 'house', 'building', 'possession', 'asset'],
            'contract': ['contract', 'agreement', 'deal', 'pact', 'treaty', 'lease'],
            'divorce': ['divorce', 'separation', 'dissolution', 'marital', 'marriage'],
            'domestic': ['domestic', 'family', 'household', 'spouse', 'wife', 'husband'],
            'violence': ['violence', 'violent', 'abuse', 'abusive', 'harm', 'hurt'],
            'cyber': ['cyber', 'online', 'internet', 'digital', 'computer', 'hacking', 'hack'],
            'consumer': ['consumer', 'customer', 'buyer', 'purchase', 'product', 'service'],
            'employment': ['employment', 'employee', 'employer', 'job', 'work', 'worker', 'salary', 'wage'],
            'bribe': ['bribe', 'bribery', 'corruption', 'corrupt', 'graft'],
            'dowry': ['dowry', 'dowry', 'marriage', 'gift'],
            'criminal': ['criminal', 'crime', 'offense', 'offence', 'illegal', 'unlawful'],
            'police': ['police', 'cop', 'officer', 'law', 'enforcement'],
            'court': ['court', 'judge', 'judicial', 'tribunal', 'hearing', 'trial'],
            'bail': ['bail', 'release', 'bond', 'surety'],
            'fine': ['fine', 'penalty', 'punishment', 'penal'],
            'prison': ['prison', 'jail', 'imprisonment', 'incarceration', 'confinement'],
            'hurt': ['hurt', 'injury', 'injure', 'wound', 'harm', 'damage'],
            'death': ['death', 'die', 'died', 'dead', 'kill', 'killing', 'murder'],
            'cheat': ['cheat', 'cheating', 'fraud', 'deceive', 'defraud'],
            'steal': ['steal', 'stolen', 'theft', 'rob', 'robbery', 'burglary'],
            'rape': ['rape', 'sexual', 'assault', 'molest', 'molestation'],
            'kidnap': ['kidnap', 'kidnapping', 'abduct', 'abduction'],
            'assault': ['assault', 'attack', 'battery', 'beat', 'beating'],
            'threaten': ['threat', 'threaten', 'intimidate', 'intimidation'],
            'tax': ['tax', 'taxation', 'income tax', 'income', 'taxable', 'assessment', 'assessee', 'deduction', 'exemption'],
            'income': ['income', 'salary', 'wages', 'earnings', 'revenue', 'profit', 'gain'],
            'cpc': ['cpc', 'civil procedure', 'civil code', 'civil suit', 'decree', 'judgment', 'plaint', 'summons'],
            'civil': ['civil', 'civil procedure', 'civil suit', 'civil court', 'civil matter'],
        }
        word_lower = word.lower()
        synonyms = [word_lower]
        for key, values in synonym_dict.items():
            if word_lower in values or any(word_lower.startswith(v[:3]) for v in values if len(v) > 3):
                synonyms.extend(values)
        return list(set(synonyms))
    
    def _calculate_relevance_score(self, section: Dict, query: str, query_words: set) -> float:
        """Calculate relevance score for a section based on query match."""
        score = 0.0
        query_lower = query.lower()
        section_title = section.get('title', '').lower()
        section_desc = section.get('description', '').lower()
        section_chapter = section.get('chapter', '').lower()
        section_text = f"{section_title} {section_desc} {section_chapter}"
        
        # Check exact word matches in title (highest weight)
        for word in query_words:
            if len(word) > 3:  # Only score meaningful words
                # Title matches are most important
                if word in section_title:
                    score += 10.0
                    # If word appears multiple times, add bonus
                    score += section_title.count(word) * 2.0
                # Description matches
                if word in section_desc:
                    score += 5.0
                    score += section_desc.count(word) * 1.0
                # Chapter matches
                if word in section_chapter:
                    score += 3.0
                # Any text match
                if word in section_text:
                    score += 1.0
        
        # Check for important crime keywords and their related terms
        crime_groups = {
            'murder': ['murder', 'killing', 'homicide', 'kill', 'killed', 'death', 'dead', 'manslaughter', 'culpable', 'attempt'],
            'theft': ['theft', 'steal', 'stolen', 'robbery', 'rob', 'burglary', 'larceny', 'dacoity'],
            'fraud': ['fraud', 'cheat', 'cheating', 'scam', 'deception', 'defraud', 'swindle'],
            'assault': ['assault', 'attack', 'battery', 'violence', 'violent', 'beat', 'beating', 'hurt', 'injure', 'grievous'],
            'rape': ['rape', 'sexual', 'assault', 'molestation', 'molest', 'abuse'],
            'kidnap': ['kidnap', 'kidnapping', 'abduction', 'abduct'],
            'threat': ['threat', 'threaten', 'intimidation', 'intimidate', 'blackmail', 'extort'],
        }
        
        # Boost score if query contains crime keywords and section is related
        for crime_type, keywords in crime_groups.items():
            if any(kw in query_lower for kw in keywords):
                # Check if section is related to this crime type
                if any(kw in section_text for kw in keywords):
                    score += 8.0  # Significant boost for crime-related matches
                    # Extra boost if it's in title
                    if any(kw in section_title for kw in keywords):
                        score += 5.0
        
        # Boost for common legal terms
        legal_terms = ['punishment', 'imprisonment', 'fine', 'bail', 'cognizable', 'non-cognizable', 'bailable', 'non-bailable']
        for term in legal_terms:
            if term in query_lower and term in section_text:
                score += 2.0
        
        # Boost score if section number is mentioned in query
        section_num = section.get('section_num', '')
        if section_num and section_num in query:
            score += 20.0  # Very high score if section number is mentioned
        
        return score
    
    def _identify_bns_sections(self, query: str) -> List[Dict]:
        """Identify specific BNS and Contract Act sections based on the query using improved matching."""
        bns_sections = []
        query_lower = query.lower()
        query_words = set(re.findall(r'\b\w+\b', query_lower))
        
        # Expand query words with synonyms
        expanded_words = set(query_words)
        for word in query_words:
            if len(word) > 3:  # Only expand meaningful words
                synonyms = self._get_synonyms(word)
                expanded_words.update(synonyms)
        
        seen = set()
        section_scores = {}  # Track scores for ranking
        
        # BNS (Bharatiya Nyaya Sanhita) - Check all sections from the stored list
        # Score and match BNS sections
        for section in self._all_bns_sections:
            sec_id = 'BNS_' + section['section']
            if sec_id not in seen:
                # Check if section matches query
                section_title = section.get('title', '').lower()
                section_desc = section.get('description', '').lower()
                section_chapter = section.get('chapter', '').lower()
                section_text = f"{section_title} {section_desc} {section_chapter}"
                
                # Calculate score first - this will help determine relevance
                score = self._calculate_relevance_score(section, query, query_words)
                
                # Always check for word matches first (more flexible)
                matches = False
                for word in expanded_words:
                    if len(word) > 2 and word in section_text:
                        matches = True
                        break
                
                # Also check if any query word is in section
                if not matches:
                    for word in query_words:
                        if len(word) > 3 and word in section_text:
                            matches = True
                            break
                
                # If score is good enough, include even without direct word match (semantic match)
                if not matches and score >= 8.0:
                    matches = True
                
                if matches and score >= 1.0:  # Lower threshold to include more relevant sections
                    section_scores[sec_id] = (section, score)
                    seen.add(sec_id)
        
        # CrPC sections from PDF
        for section in getattr(self, '_crpc_pdf_sections', []):
            law_prefix = section.get('law_name', 'CrPC').replace(' ', '_').replace('(', '').replace(')', '').replace(',', '')
            sec_id = f'{law_prefix}_{section["section"]}'
            if sec_id not in seen:
                section_title = section.get('title', '').lower()
                section_desc = section.get('description', '').lower()
                section_text = f"{section_title} {section_desc}"
                
                score = self._calculate_relevance_score(section, query, query_words)
                matches = False
                for word in expanded_words:
                    if len(word) > 2 and word in section_text:
                        matches = True
                        break
                
                if not matches:
                    for word in query_words:
                        if len(word) > 2 and word in section_text:
                            matches = True
                            break
                
                if not matches and score >= 5.0:
                    matches = True
                
                if matches and score >= 0.5:
                    section_scores[sec_id] = (section, score)
                    seen.add(sec_id)
        
        # Combined BNS/BSA/BNSS datasets (with Punishment column) - Unified Search
        # This is the main source for BNS sections (Ritik dataset)
        for section in self._all_bns_combined:
            # Use law_name to create unique ID
            law_prefix = section.get('law_name', 'BNS').replace(' ', '_').replace('(', '').replace(')', '').replace(',', '')
            sec_id = f'{law_prefix}_{section["section"]}'
            if sec_id not in seen:
                # Check if section matches query
                section_title = section.get('title', '').lower()
                section_desc = section.get('description', '').lower()
                section_chapter = section.get('chapter', '').lower()
                section_offense = section.get('offense', '').lower()
                section_text = f"{section_title} {section_desc} {section_chapter} {section_offense}"
                
                # Calculate score first - this will help determine relevance
                score = self._calculate_relevance_score(section, query, query_words)
                
                # More lenient matching - check for any word match
                matches = False
                for word in expanded_words:
                    if len(word) > 2 and word in section_text:
                        matches = True
                        break
                
                # Also check if any query word is in section
                if not matches:
                    for word in query_words:
                        if len(word) > 2 and word in section_text:  # Changed from 3 to 2 for more matches
                            matches = True
                            break
                
                # If score is good enough, include even without direct word match (semantic match)
                if not matches and score >= 5.0:  # Lowered threshold from 8.0 to 5.0
                    matches = True
                
                # Lower threshold to include more sections
                if matches and score >= 0.5:  # Changed from 1.0 to 0.5
                    section_scores[sec_id] = (section, score)
                    seen.add(sec_id)
        
        # Income Tax Act sections
        for section in self._income_tax_sections:
            sec_id = 'IT_' + section['section']
            if sec_id not in seen:
                section_title = section.get('title', '').lower()
                section_desc = section.get('description', '').lower()
                section_text = f"{section_title} {section_desc}"
                
                score = self._calculate_relevance_score(section, query, query_words)
                matches = False
                for word in expanded_words:
                    if len(word) > 2 and word in section_text:
                        matches = True
                        break
                
                if not matches:
                    for word in query_words:
                        if len(word) > 3 and word in section_text:
                            matches = True
                            break
                
                if not matches and score >= 8.0:
                    matches = True
                
                if matches and score >= 1.0:
                    section_scores[sec_id] = (section, score)
                    seen.add(sec_id)
        
        # CPC sections
        for section in self._cpc_sections:
            sec_id = 'CPC_' + section['section']
            if sec_id not in seen:
                section_title = section.get('title', '').lower()
                section_desc = section.get('description', '').lower()
                section_text = f"{section_title} {section_desc}"
                
                score = self._calculate_relevance_score(section, query, query_words)
                matches = False
                for word in expanded_words:
                    if len(word) > 2 and word in section_text:
                        matches = True
                        break
                
                if not matches:
                    for word in query_words:
                        if len(word) > 3 and word in section_text:
                            matches = True
                            break
                
                if not matches and score >= 8.0:
                    matches = True
                
                if matches and score >= 1.0:
                    section_scores[sec_id] = (section, score)
                    seen.add(sec_id)
        
        # Contract Act sections
        for word in expanded_words:
            for section in self._contract_keyword_map.get(word, []):
                sec_id = 'CONTRACT_' + section['section']
                if sec_id not in seen:
                    score = self._calculate_relevance_score(section, query, query_words)
                    section_scores[sec_id] = (section, score)
                    seen.add(sec_id)
        
        # Sort by score (highest first) and return
        sorted_sections = sorted(section_scores.items(), key=lambda x: x[1][1], reverse=True)
        bns_sections = [section for _, (section, _) in sorted_sections]
        
        # If no sections found with expanded search, try searching in combined dataset with even more lenient criteria
        if not bns_sections:
            print("⚠️ No BNS sections found with standard search, trying lenient search...")
            for section in self._all_bns_combined:
                section_text = f"{section.get('title', '')} {section.get('description', '')} {section.get('offense', '')}".lower()
                # Check if ANY word from query appears in section
                for word in query_words:
                    if len(word) > 2 and word in section_text:
                        sec_id = f"BNS_LENIENT_{section['section']}"
                        if sec_id not in seen:
                            bns_sections.append(section)
                            seen.add(sec_id)
                            break
        
        # If still no sections, try keyword map (old method)
        if not bns_sections:
            for word in query_words:
                if len(word) > 2:  # Changed from 3 to 2
                    for section in self._bns_keyword_map.get(word, []):
                        sec_id = 'BNS_' + section['section']
                        if sec_id not in seen:
                            bns_sections.append(section)
                            seen.add(sec_id)
        
        print(f"✅ Found {len(bns_sections)} BNS sections for query")
        return bns_sections[:20]  # Return top 20 most relevant sections
    
    def _preprocess_query(self, query: str) -> str:
        """Clean and preprocess the user query with Hindi support"""
        # Convert to lowercase for analysis
        cleaned = query.lower().strip()
        # Remove extra whitespace
        cleaned = re.sub(r'\s+', ' ', cleaned)

        # Hindi to English translation for common legal terms
        hindi_translations = {
            'चोरी': 'theft burglary robbery steal stolen',
            'हत्या': 'murder killing homicide kill killed death dead',
            'धोखाधड़ी': 'fraud cheating scam',
            'रिश्वत': 'bribery corruption',
            'घरेलू हिंसा': 'domestic violence abuse',
            'बलात्कार': 'rape sexual assault',
            'अपहरण': 'kidnapping abduction',
            'मारपीट': 'assault battery attack',
            'धमकी': 'threat intimidation blackmail',
            'संपत्ति': 'property estate land',
            'किराया': 'rent rental lease',
            'मकान मालिक': 'landlord owner',
            'किरायेदार': 'tenant renter',
            'जमानत': 'security deposit bail',
            'नौकरी': 'job employment work',
            'तनख्वाह': 'salary wages payment',
            'बर्खास्तगी': 'dismissal termination firing',
            'शादी': 'marriage wedding',
            'तलाक': 'divorce separation',
            'गुजारा भत्ता': 'maintenance alimony support',
            'उपभोक्ता': 'consumer customer',
            'खराब सामान': 'defective product faulty item',
            'वारंटी': 'warranty guarantee',
            'रिफंड': 'refund return money',
            'साइबर क्राइम': 'cyber crime online crime',
            'ऑनलाइन धोखाधड़ी': 'online fraud internet scam',
            'हैकिंग': 'hacking breach',
            'पुलिस': 'police cop',
            'एफआईआर': 'fir report complaint',
            'शिकायत': 'complaint grievance',
            'कानूनी कार्रवाई': 'legal action lawsuit',
            'वकील': 'lawyer attorney advocate',
            'अदालत': 'court tribunal',
            'न्यायाधीश': 'judge magistrate',
            'केस': 'case matter',
            'मुकदमा': 'lawsuit suit case',
            'गहने': 'jewelry ornaments',
            'पैसे': 'money cash',
            'रुपये': 'rupees money amount',
            'बैंक': 'bank',
            'ऋण': 'loan debt',
            'बीमा': 'insurance',
            'नुकसान': 'damage loss harm',
            'मुआवजा': 'compensation damages',
            'अपराध': 'crime offense',
            'कैद': 'imprisonment jail',
            'जुर्माना': 'fine penalty',
            'छुट्टी': 'leave vacation holiday',
            'दिन': 'day days',
            'महीना': 'month',
            'साल': 'year',
            'तुरंत': 'immediately urgent',
            'डर': 'fear scared',
            'सुरक्षा': 'safety security',
            'हिंसा': 'violence force',
            'मदद': 'help assistance'
        }

        # Replace Hindi terms with English equivalents
        for hindi, english in hindi_translations.items():
            if hindi in query:
                cleaned += f" {english}"

        # Hinglish (Roman Hindi) to English translations for better understanding
        hinglish_translations = {
            'chori': 'theft burglary robbery steal stolen',
            'chor': 'thief burglary robbery',
            'hatya': 'murder killing homicide',
            'katl': 'murder killing homicide',
            'dhokha': 'fraud cheating scam',
            'dhokadhadi': 'fraud cheating scam',
            'riswat': 'bribery corruption',
            'ghar ki hinsa': 'domestic violence abuse',
            'ghar me hinsa': 'domestic violence abuse',
            'balatkar': 'rape sexual assault',
            'apaharan': 'kidnapping abduction',
            'marpit': 'assault battery attack',
            'pitai': 'assault beating hurt',
            'dhamki': 'threat intimidation blackmail',
            'zamin': 'property land estate',
            'zameen': 'property land estate',
            'kiraya': 'rent rental lease',
            'makaan malik': 'landlord owner',
            'kirayedar': 'tenant renter',
            'kiraydar': 'tenant renter',
            'jama pesa': 'security deposit bail',
            'naukri': 'job employment work',
            'tankhwa': 'salary wages payment',
            'barkhast': 'dismissal termination firing',
            'shaadi': 'marriage wedding',
            'talaq': 'divorce separation',
            'gujara bhatta': 'maintenance alimony support',
            'upbhokta': 'consumer customer',
            'kharaab samaan': 'defective product faulty item',
            'warranty': 'warranty guarantee',
            'refund': 'refund return money',
            'cyber crime': 'cyber crime online crime',
            'online fraud': 'online fraud internet scam',
            'hacking': 'hacking breach',
            'police': 'police cop',
            'fir': 'fir report complaint',
            'shikayat': 'complaint grievance',
            'kanuni karwai': 'legal action lawsuit',
            'vakil': 'lawyer attorney advocate',
            'adalat': 'court tribunal',
            'nyayadhish': 'judge magistrate',
            'case': 'case matter',
            'mukadma': 'lawsuit suit case',
            'gehne': 'jewelry ornaments',
            'paise': 'money cash',
            'rupaye': 'rupees money amount',
            'bank': 'bank',
            'rin': 'loan debt',
            'beema': 'insurance',
            'nuksan': 'damage loss harm',
            'muawza': 'compensation damages',
            'apraad': 'crime offense',
            'kaid': 'imprisonment jail',
            'jurmana': 'fine penalty',
            'chutti': 'leave vacation holiday',
            'mahina': 'month',
            'saal': 'year',
            'turant': 'immediately urgent',
            'dar': 'fear scared',
            'suraksha': 'safety security',
            'hinsa': 'violence force',
            'madad': 'help assistance',
        }

        for hinglish, english in hinglish_translations.items():
            if hinglish in cleaned:
                cleaned += f" {english}"

        return cleaned
    
    def _identify_relevant_laws(self, query: str) -> List[Dict]:
        """Identify relevant Indian laws based on the query"""
        relevant_laws = []
        
        # Check against legal database
        for category, laws in self.legal_db.get_all_laws().items():
            for law_name, law_info in laws.items():
                # Check if any keywords match
                for keyword in law_info.get('keywords', []):
                    if keyword.lower() in query:
                        relevant_laws.append({
                            'category': category,
                            'name': law_name,
                            'sections': law_info.get('relevant_sections', []),
                            'description': law_info.get('description', '')
                        })
                        break
        
        return relevant_laws
    
    def _determine_case_type(self, query: str) -> str:
        """Determine if the case is civil or criminal"""
        criminal_indicators = [
            'theft', 'murder', 'assault', 'fraud', 'cheating', 'rape', 'dowry',
            'domestic violence', 'harassment', 'bribery', 'corruption', 'fir',
            'police', 'arrest', 'bail', 'criminal', 'offense', 'crime'
        ]
        
        civil_indicators = [
            'contract', 'property', 'rent', 'lease', 'divorce', 'maintenance',
            'inheritance', 'will', 'consumer', 'defamation', 'negligence',
            'breach', 'damages', 'compensation', 'civil', 'suit', 'cpc',
            'decree', 'plaint', 'summons', 'tax', 'income tax', 'assessment'
        ]
        
        criminal_score = sum(1 for indicator in criminal_indicators if indicator in query)
        civil_score = sum(1 for indicator in civil_indicators if indicator in query)
        
        if criminal_score > civil_score:
            return "Criminal"
        elif civil_score > criminal_score:
            return "Civil"
        else:
            return "Civil/Criminal (Mixed)"
    
    def _extract_legal_concepts(self, query: str) -> List[str]:
        """Extract key legal concepts from the query"""
        concepts = []
        
        for category, keywords in self.keywords.items():
            for keyword in keywords:
                if keyword.lower() in query:
                    concepts.append(category)
                    break
        
        return list(set(concepts))  # Remove duplicates
    
    def _generate_summary(self, query: str) -> str:
        """Generate a summary of the user's problem"""
        # Simple summarization - in a real implementation, you might use NLP
        if len(query) > 200:
            return query[:200] + "..."
        return query
    
    def _identify_rights(self, concepts: List[str], laws: List[Dict], is_hindi: bool = False) -> List[str]:
        """Identify user's rights based on legal concepts and applicable laws"""
        rights = []

        # Rights based on concepts (bilingual)
        if is_hindi:
            rights_mapping = {
                'property': [
                    "संपत्ति के शांतिपूर्ण उपभोग का अधिकार / Right to peaceful enjoyment of property",
                    "संपत्ति विवादों के लिए कानूनी उपाय का अधिकार / Right to seek legal remedies",
                    "उचित दस्तावेजीकरण और पंजीकरण का अधिकार / Right to proper documentation"
                ],
                'employment': [
                    "उचित वेतन और समय पर भुगतान का अधिकार / Right to fair wages",
                    "सुरक्षित कार्य परिस्थितियों का अधिकार / Right to safe working conditions",
                    "अनुचित बर्खास्तगी के खिलाफ शिकायत का अधिकार / Right to file complaints against unfair dismissal"
                ],
                'consumer': [
                    "गुणवत्तापूर्ण वस्तुओं और सेवाओं का अधिकार / Right to quality goods and services",
                    "दोषपूर्ण उत्पादों के लिए मुआवजे का अधिकार / Right to compensation for defective products",
                    "उपभोक्ता शिकायत दर्ज करने का अधिकार / Right to file consumer complaints"
                ],
                'family': [
                    "भरण-पोषण और सहायता का अधिकार / Right to maintenance and support",
                    "संपत्ति के उचित बंटवारे का अधिकार / Right to fair division of assets",
                    "बच्चों की हिरासत का अधिकार / Right to custody of children"
                ],
                'criminal': [
                    "एफआईआर दर्ज करने का अधिकार / Right to file FIR",
                    "कानूनी प्रतिनिधित्व का अधिकार / Right to legal representation",
                    "निष्पक्ष सुनवाई का अधिकार / Right to fair trial"
                ]
            }

            # General constitutional rights in Hindi
            general_rights = [
                "न्याय के लिए अदालत में जाने का अधिकार (अनुच्छेद 32) / Right to approach courts (Article 32)",
                "कानूनी सहायता का अधिकार / Right to legal aid",
                "सुनवाई और सबूत पेश करने का अधिकार / Right to be heard and present evidence"
            ]
        else:
            rights_mapping = {
                'property': [
                    "Right to peaceful enjoyment of property",
                    "Right to seek legal remedies for property disputes",
                    "Right to proper documentation and registration"
                ],
                'employment': [
                    "Right to fair wages and timely payment",
                    "Right to safe working conditions",
                    "Right to file complaints against unfair dismissal"
                ],
                'consumer': [
                    "Right to quality goods and services",
                    "Right to seek compensation for defective products",
                    "Right to file consumer complaints"
                ],
                'family': [
                    "Right to maintenance and support",
                    "Right to fair division of assets",
                    "Right to custody of children (best interest principle)"
                ],
                'criminal': [
                    "Right to file FIR",
                    "Right to legal representation",
                    "Right to fair trial and due process"
                ]
            }

            general_rights = [
                "Right to approach courts for justice (Article 32)",
                "Right to legal aid if unable to afford lawyer",
                "Right to be heard and present evidence"
            ]

        for concept in concepts:
            if concept in rights_mapping:
                rights.extend(rights_mapping[concept])

        # Add general constitutional rights
        rights.extend(general_rights)

        return list(set(rights))  # Remove duplicates
    
    def _analyze_consequences(self, concepts: List[str], case_type: str, is_hindi: bool = False) -> Dict:
        """Analyze possible positive and negative outcomes with Hindi support"""
        consequences = {
            'positive': [],
            'negative': []
        }

        if "Criminal" in case_type or "आपराधिक" in case_type:
            if is_hindi:
                consequences['positive'] = [
                    "उचित कानूनी माध्यमों से न्याय / Justice through proper legal channels",
                    "मुआवजा/क्षतिपूर्ति (यदि लागू हो) / Compensation/restitution if applicable",
                    "भविष्य के अपराधों की रोकथाम / Prevention of future crimes",
                    "समान मामलों के लिए कानूनी मिसाल / Legal precedent for similar cases"
                ]
                consequences['negative'] = [
                    "समय लेने वाली कानूनी प्रक्रिया / Time-consuming legal process",
                    "कार्यवाही के दौरान भावनात्मक तनाव / Emotional stress during proceedings",
                    "कानूनी प्रतिनिधित्व की संभावित लागत / Potential costs for legal representation",
                    "सबूतों पर निर्भर अनिश्चित परिणाम / Uncertain outcome depending on evidence"
                ]
            else:
                consequences['positive'] = [
                    "Justice through proper legal channels",
                    "Compensation/restitution if applicable",
                    "Prevention of future crimes",
                    "Legal precedent for similar cases"
                ]
                consequences['negative'] = [
                    "Time-consuming legal process",
                    "Emotional stress during proceedings",
                    "Potential costs for legal representation",
                    "Uncertain outcome depending on evidence"
                ]
        else:  # Civil
            if is_hindi:
                consequences['positive'] = [
                    "मौद्रिक मुआवजा/हर्जाना / Monetary compensation/damages",
                    "अनुबंधों का विशिष्ट प्रदर्शन / Specific performance of contracts",
                    "विवादों का कानूनी समाधान / Legal resolution of disputes",
                    "अधिकारों की बहाली / Restoration of rights"
                ]
                consequences['negative'] = [
                    "उच्च मुकदमेबाजी लागत / High litigation costs",
                    "लंबी अदालती प्रक्रियाएं / Lengthy court procedures",
                    "दूसरे पक्ष के साथ रिश्ते में नुकसान / Relationship damage with other party",
                    "प्रति-दावों का जोखिम / Risk of counter-claims"
                ]
            else:
                consequences['positive'] = [
                    "Monetary compensation/damages",
                    "Specific performance of contracts",
                    "Legal resolution of disputes",
                    "Restoration of rights"
                ]
                consequences['negative'] = [
                    "High litigation costs",
                    "Lengthy court procedures",
                    "Relationship damage with other party",
                    "Risk of counter-claims"
                ]

        return consequences
    
    def _suggest_actions(self, concepts: List[str], case_type: str, laws: List[Dict], is_hindi: bool = False) -> List[str]:
        """Suggest specific actions the user should take with Hindi support"""
        actions = []

        if "Criminal" in case_type or "आपराधिक" in case_type:
            if is_hindi:
                actions = [
                    "तुरंत निकटतम पुलिस स्टेशन में एफआईआर दर्ज करें / File FIR at nearest police station immediately",
                    "सभी सबूत इकट्ठे करें और संरक्षित करें (दस्तावेज, फोटो, गवाह) / Gather and preserve all evidence",
                    "कानूनी प्रतिनिधित्व के लिए आपराधिक वकील से सलाह लें / Consult a criminal lawyer",
                    "सभी दस्तावेजों और पत्राचार की प्रतियां रखें / Keep copies of all documents",
                    "मामले की प्रगति पर नियमित रूप से फॉलो अप करें / Follow up regularly on case progress"
                ]
            else:
                actions = [
                    "File an FIR at the nearest police station immediately",
                    "Gather and preserve all evidence (documents, photos, witnesses)",
                    "Consult a criminal lawyer for legal representation",
                    "Keep copies of all documents and correspondence",
                    "Follow up regularly on the case progress"
                ]
        else:  # Civil
            if is_hindi:
                actions = [
                    "दूसरे पक्ष को कानूनी नोटिस भेजें / Send a legal notice to the other party",
                    "सभी संबंधित दस्तावेज और सबूत इकट्ठे करें / Gather all relevant documents and evidence",
                    "अपने मुद्दे में विशेषज्ञ दीवानी वकील से सलाह लें / Consult a civil lawyer specializing in your issue",
                    "यदि संभव हो तो मध्यस्थता या पंचाट का प्रयास करें / Attempt mediation or arbitration if possible",
                    "अन्य उपाय असफल होने पर दीवानी मुकदमा दायर करें / File a civil suit if other remedies fail"
                ]
            else:
                actions = [
                    "Send a legal notice to the other party",
                    "Gather all relevant documents and evidence",
                    "Consult a civil lawyer specializing in your issue",
                    "Attempt mediation or arbitration if possible",
                    "File a civil suit if other remedies fail"
                ]

        # Add concept-specific actions
        if 'consumer' in concepts:
            if is_hindi:
                actions.extend([
                    "उपभोक्ता फोरम में शिकायत दर्ज करें / File complaint with Consumer Forum",
                    "पहले कंपनी की ग्राहक सेवा से संपर्क करें / Contact company's customer service first",
                    "सभी बिल, रसीदें और वारंटी दस्तावेज रखें / Keep all bills, receipts, and warranty documents"
                ])
            else:
                actions.extend([
                    "File complaint with Consumer Forum",
                    "Contact company's customer service first",
                    "Keep all bills, receipts, and warranty documents"
                ])

        if 'employment' in concepts:
            if is_hindi:
                actions.extend([
                    "श्रम आयुक्त के पास शिकायत दर्ज करें / File complaint with Labor Commissioner",
                    "यदि लागू हो तो औद्योगिक न्यायाधिकरण से संपर्क करें / Approach Industrial Tribunal if applicable",
                    "सभी कार्यक्षेत्र की घटनाओं का दस्तावेजीकरण करें / Document all workplace incidents"
                ])
            else:
                actions.extend([
                    "File complaint with Labor Commissioner",
                    "Approach Industrial Tribunal if applicable",
                    "Document all workplace incidents"
                ])

        return actions
    
    def _call_chatgpt(self, prompt: str, max_tokens: int = None) -> str:
        """Call ChatGPT API with a prompt (optimized for speed)"""
        if not self.chatgpt_enabled:
            return None
        
        if max_tokens is None:
            max_tokens = min(self.max_tokens, 400)  # Default to 400 for faster responses
        # Further trim tokens in fast mode for quicker replies
        if self.fast_mode:
            max_tokens = min(max_tokens, 180)
        
        try:
            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert Indian legal advisor. Provide accurate, concise legal guidance. Be specific, practical, and clear. Respond in the requested language."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=max_tokens,
                temperature=0.5 if self.fast_mode else 0.6  # Slightly lower for faster, more consistent responses
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"ChatGPT API call error: {e}")
            return None
    
    def _get_chatgpt_summary(self, query: str, case_type: str, is_hindi: bool) -> str:
        """Get enhanced summary from ChatGPT (optimized for speed)"""
        language = "Hindi" if is_hindi else "English"
        prompt = f"""Analyze this Indian legal query and provide a concise summary in {language}:

Query: {query}
Case Type: {case_type}

Provide a clear summary (2-3 sentences) explaining the legal issue and key problems. Be specific and professional."""
        
        return self._call_chatgpt(prompt, max_tokens=200)  # Reduced from 300
    
    def _get_chatgpt_rights(self, query: str, concepts: List[str], laws: List[Dict], is_hindi: bool) -> List[str]:
        """Get enhanced rights list from ChatGPT (optimized for speed)"""
        language = "Hindi" if is_hindi else "English"
        laws_str = ", ".join([law['name'] for law in laws[:3]])  # Reduced from 5
        concepts_str = ", ".join(concepts[:3])  # Reduced from 5
        
        prompt = f"""List 5-6 specific legal rights for this Indian legal case in {language}:

Query: {query}
Laws: {laws_str}

Format as numbered list. Include constitutional and statutory rights."""
        
        response = self._call_chatgpt(prompt, max_tokens=350)  # Reduced from 600
        if response:
            # Parse the response into a list
            lines = [line.strip() for line in response.split('\n') if line.strip()]
            rights = []
            for line in lines:
                # Remove numbering if present
                cleaned = re.sub(r'^\d+[\.\)]\s*', '', line)
                cleaned = re.sub(r'^[-*]\s*', '', cleaned)
                if cleaned and len(cleaned) > 10:
                    rights.append(cleaned)
            return rights[:7] if rights else None
        return None
    
    def _get_chatgpt_consequences(self, query: str, concepts: List[str], case_type: str, is_hindi: bool) -> Dict:
        """Get enhanced consequences from ChatGPT (optimized for speed)"""
        language = "Hindi" if is_hindi else "English"
        prompt = f"""Provide consequences for this Indian legal case in {language}:

Query: {query}
Case Type: {case_type}

Format:
POSITIVE:
- [3 outcomes]

NEGATIVE:
- [3 challenges]"""
        
        response = self._call_chatgpt(prompt, max_tokens=300)  # Reduced from 500
        if response:
            consequences = {'positive': [], 'negative': []}
            current_section = None
            
            for line in response.split('\n'):
                line = line.strip()
                if 'POSITIVE' in line.upper() or 'BENEFIT' in line.upper():
                    current_section = 'positive'
                elif 'NEGATIVE' in line.upper() or 'CHALLENGE' in line.upper():
                    current_section = 'negative'
                elif line.startswith('-') or line.startswith('*') or re.match(r'^\d+[\.\)]', line):
                    cleaned = re.sub(r'^[-*\d+\.\)]\s*', '', line)
                    if cleaned and len(cleaned) > 10:
                        if current_section:
                            consequences[current_section].append(cleaned)
            
            if consequences['positive'] or consequences['negative']:
                return consequences
        
        return None
    
    def _get_chatgpt_actions(self, query: str, concepts: List[str], case_type: str, laws: List[Dict], is_hindi: bool) -> List[str]:
        """Get enhanced action plan from ChatGPT (optimized for speed)"""
        language = "Hindi" if is_hindi else "English"
        laws_str = ", ".join([law['name'] for law in laws[:3]])  # Reduced from 5
        
        prompt = f"""Provide 5-6 actionable steps for this Indian legal case in {language}:

Query: {query}
Case Type: {case_type}
Laws: {laws_str}

Format as numbered list. Include immediate actions, documentation, and legal procedures."""
        
        response = self._call_chatgpt(prompt, max_tokens=400)  # Reduced from 700
        if response:
            lines = [line.strip() for line in response.split('\n') if line.strip()]
            actions = []
            for line in lines:
                cleaned = re.sub(r'^\d+[\.\)]\s*', '', line)
                cleaned = re.sub(r'^[-*]\s*', '', cleaned)
                if cleaned and len(cleaned) > 15:
                    actions.append(cleaned)
            return actions[:7] if actions else None
        return None

    def _enhance_bns_sections_with_chatgpt(self, sections: List[Dict], is_hindi: bool) -> None:
        """Use ChatGPT to enhance punishment, bail and comments for detected BNS sections in-place (optimized for speed)."""
        if not self.chatgpt_enabled:
            return

        language = "Hindi" if is_hindi else "English"

        # Limit to top 3 sections only for faster processing (reduced from 5)
        for section in sections[:3]:
            prompt = f"""You are an expert Indian legal advisor specializing in Bharatiya Nyaya Sanhita (BNS) 2023 and Indian criminal law.

For the following legal section, provide detailed, accurate information in {language}:

Section: {section.get('section')}
Law Name: {section.get('law_name')}
Title: {section.get('title')}
Description: {section.get('description')}
Current Punishment Info: {section.get('punishment')}
Current Bail Info: {section.get('bail')}
FIR Type: {section.get('fir_type')}

Please provide:
1. PUNISHMENT: A clear, detailed explanation of the punishment/sentence (imprisonment duration, fine amount, or both). Be specific about minimum and maximum punishment if applicable. Format: "Punishment: [detailed explanation]"

2. BAIL: Explain whether this offense is bailable or non-bailable, conditions for bail, and any special circumstances. Format: "Bail: [detailed explanation]"

3. COMMENT: A helpful 1-2 line practical advice or important note for someone facing this charge. Format: "Comment: [helpful advice]"

Respond ONLY in the format above with clear labels. Be accurate and cite specific provisions when possible.

Respond strictly in this format:
Punishment: <your punishment explanation>
Bail: <your bail explanation>
Comment: <your short helpful comment>"""

            response = self._call_chatgpt(prompt, max_tokens=200)  # Reduced from 300 for speed
            if not response:
                continue

            # Parse simple key: value lines
            punishment_text = None
            bail_text = None
            comment_text = None

            for line in response.split('\n'):
                line = line.strip()
                if line.lower().startswith("punishment:"):
                    punishment_text = line.split(":", 1)[1].strip()
                elif line.lower().startswith("bail:"):
                    bail_text = line.split(":", 1)[1].strip()
                elif line.lower().startswith("comment:"):
                    comment_text = line.split(":", 1)[1].strip()

            if punishment_text:
                section['punishment'] = punishment_text
            if bail_text:
                section['bail'] = bail_text
            if comment_text:
                section['comment'] = comment_text
    
    def _get_bns_sections_from_chatgpt(self, user_query: str, cleaned_query: str, is_hindi: bool) -> List[Dict]:
        """If no BNS sections found in database, use ChatGPT to identify relevant BNS sections"""
        if not self.chatgpt_enabled:
            return []
        
        language = "Hindi" if is_hindi else "English"
        
        prompt = f"""You are an expert in Bharatiya Nyaya Sanhita (BNS) 2023, the new Indian criminal code that replaced IPC.

Based on this legal query, identify 3-5 most relevant BNS sections that apply:

Query: {user_query}

Provide the response in this exact format (one section per block):

SECTION: [section number]
TITLE: [section title/offense name]
DESCRIPTION: [brief description of what this section covers]
PUNISHMENT: [punishment details - imprisonment, fine, or both]
BAIL: [whether bailable or non-bailable, conditions if any]

[Repeat for each section]

Respond in {language}. Be specific and accurate."""
        
        response = self._call_chatgpt(prompt, max_tokens=800)
        if not response:
            return []
        
        # Parse the ChatGPT response into section dictionaries
        sections = []
        current_section = {}
        
        for line in response.split('\n'):
            line = line.strip()
            if not line:
                if current_section:
                    # Add default fields if missing
                    if 'section' not in current_section:
                        continue
                    current_section.setdefault('law_name', 'Bharatiya Nyaya Sanhita (BNS) 2023')
                    current_section.setdefault('fir_type', 'Cognizable')
                    current_section.setdefault('chapter', 'General')
                    current_section.setdefault('section_num', current_section['section'].replace('Section ', ''))
                    sections.append(current_section)
                    current_section = {}
                continue
            
            if line.upper().startswith('SECTION:'):
                if current_section:
                    sections.append(current_section)
                current_section = {}
                section_num = line.split(':', 1)[1].strip()
                current_section['section'] = f'Section {section_num}' if not section_num.startswith('Section') else section_num
                current_section['section_num'] = section_num.replace('Section ', '').strip()
            elif line.upper().startswith('TITLE:'):
                current_section['title'] = line.split(':', 1)[1].strip()
            elif line.upper().startswith('DESCRIPTION:'):
                current_section['description'] = line.split(':', 1)[1].strip()
            elif line.upper().startswith('PUNISHMENT:'):
                current_section['punishment'] = line.split(':', 1)[1].strip()
            elif line.upper().startswith('BAIL:'):
                current_section['bail'] = line.split(':', 1)[1].strip()
        
        # Add last section if exists
        if current_section and 'section' in current_section:
            current_section.setdefault('law_name', 'Bharatiya Nyaya Sanhita (BNS) 2023')
            current_section.setdefault('fir_type', 'Cognizable')
            current_section.setdefault('chapter', 'General')
            current_section.setdefault('section_num', current_section['section'].replace('Section ', ''))
            sections.append(current_section)
        
        print(f"✅ ChatGPT identified {len(sections)} BNS sections")
        return sections[:5]  # Return top 5
