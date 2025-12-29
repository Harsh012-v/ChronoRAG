import spacy
from typing import List, Dict, Any
from loguru import logger
import uuid
from datetime import datetime
from ..db.models import Fact

class FactExtractor:
    def __init__(self):
        try:
            # Load small model for efficiency, should be downloaded in setup
            self.nlp = spacy.load("en_core_web_sm")
        except:
            logger.warning("spaCy model 'en_core_web_sm' not found. Facts will not be extracted.")
            self.nlp = None

    def extract_facts(self, article_id: uuid.UUID, content: str) -> List[Fact]:
        if not self.nlp:
            return []
        
        doc = self.nlp(content)
        facts = []
        
        # Simple sentence-based fact extraction for MVP
        for sent in doc.sents:
            # Check if sentence contains entities (potential facts)
            if len(sent.ents) > 0:
                fact = Fact(
                    id=uuid.uuid4(),
                    article_id=article_id,
                    fact_text=sent.text.strip(),
                    entities=[{"text": ent.text, "label": ent.label_} for ent in sent.ents],
                    confidence_score=0.8, # Placeholder
                    last_verified=datetime.now()
                )
                facts.append(fact)
        
        return facts

fact_extractor = FactExtractor()
