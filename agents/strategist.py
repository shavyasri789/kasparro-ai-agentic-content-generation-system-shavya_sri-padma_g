from core.agent import BaseAgent
from core.messaging import Message
from typing import Dict, List, Any
import random

class StrategistAgent(BaseAgent):
    """
    Responsible for defining the content strategy:
    - Generating questions
    - Inventing a comparison product
    - Structuring the content plan
    """
    def process(self, message: Message) -> Message:
        if message.message_type == "DATA_PROCESSED":
            product_data = message.content
            self.log("Received structured data. Developing content strategy...")
            
            # 1. Generate Questions
            questions = self._generate_questions(product_data)
            
            # 2. Create Comparison Product
            comp_product = self._create_fictional_competitor(product_data)
            
            # 3. Assemble Plan
            plan = {
                "product_data": product_data,
                "generated_questions": questions,
                "comparison_product": comp_product
            }
            
            return self.send(
                receiver="ContentWriterAgent",
                content=plan,
                message_type="CONTENT_PLAN"
            )
        return None

    def _generate_questions(self, data: Dict) -> List[Dict]:
        """Generates categorize questions based on product data."""
        name = data['product_name']
        skin_type = data['skin_type']
        ingredients = data['key_ingredients']
        
        # Rule-based generation to ensure > 15 questions
        questions = [
            # Usage Category
            {"q": f"How often should I use {name}?", "category": "Usage", "a": f"See instructions: {data['how_to_use']}"},
            {"q": "Can I use this in the morning?", "category": "Usage", "a": "Yes, apply before sunscreen."},
            {"q": "Do I need to wash my face first?", "category": "Usage", "a": "Yes, apply to clean skin."},
            {"q": "How many drops do I need?", "category": "Usage", "a": "2-3 drops is sufficient."},
            
            # Safety Category
            {"q": f"Is {name} safe for sensitive skin?", "category": "Safety", "a": f"Note: {data['side_effects']}"},
            {"q": "Will this cause irritation?", "category": "Safety", "a": "Mild tingling may occur."},
            {"q": "Can I use this with other active ingredients?", "category": "Safety", "a": "Consult a dermatologist if mixing actives."},
            {"q": "Is it non-comedogenic?", "category": "Safety", "a": f"It is formulated for {skin_type} skin."},
            
            # Information Category
            {"q": f"What are the key ingredients in {name}?", "category": "Informational", "a": f"It contains {ingredients}."},
            {"q": f"What is the concentration of Vitamin C?", "category": "Informational", "a": f"It has {data['concentration']}."},
            {"q": "What benefits can I expect?", "category": "Informational", "a": f"{data['benefits']}."},
            {"q": "How long until I see results?", "category": "Informational", "a": "Results vary, but consistent use is key."},
            
            # Purchase/Value
            {"q": "What is the price?", "category": "Purchase", "a": f"It is priced at {data['price']}."},
            {"q": "Is this good for oily skin?", "category": "Purchase", "a": f"Yes, perfect for {skin_type}."},
            {"q": "Where can I buy it?", "category": "Purchase", "a": "Available at leading online retailers."}
        ]
        return questions

    def _create_fictional_competitor(self, data: Dict) -> Dict:
        """Creates a fictional 'Product B' for comparison."""
        return {
            "name": "DullnessFighter Serum B",
            "concentration": "5% Vitamin C",
            "skin_type": "All Skin Types",
            "key_ingredients": "Vitamin C, Glycerin",
            "benefits": "Hydration",
            "price": 899 # Intentionally higher for comparison
        }
