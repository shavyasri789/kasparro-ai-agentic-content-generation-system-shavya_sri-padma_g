from core.agent import BaseAgent
from core.messaging import Message
from typing import Dict, Any, List
from templates.definitions import PRODUCT_PAGE_TEMPLATE, FAQ_PAGE_TEMPLATE, COMPARISON_PAGE_TEMPLATE
from logic import content_blocks

class ContentWriterAgent(BaseAgent):
    """
    Responsible for generating the actual content by filling templates
    with data processed by logic blocks.
    """
    def process(self, message: Message) -> Message:
        if message.message_type == "CONTENT_PLAN":
            plan = message.content
            self.log("Received content plan. Generating content pages...")
            
            product_data = plan['product_data']
            questions = plan['generated_questions']
            comp_product = plan['comparison_product']

            # 1. Generate Product Page
            product_page = self._fill_product_page(product_data)
            
            # 2. Generate FAQ Page
            faq_page = self._fill_faq_page(product_data, questions)
            
            # 3. Generate Comparison Page
            comparison_page = self._fill_comparison_page(product_data, comp_product)
            
            drafts = {
                "product_page": product_page,
                "faq_page": faq_page,
                "comparison_page": comparison_page
            }
            
            return self.send(
                receiver="QualityAssuranceAgent",
                content=drafts,
                message_type="DRAFT_CONTENT"
            )
        return None

    def _fill_product_page(self, data: Dict) -> Dict:
        # Use logic blocks to transform data
        benefits_list = content_blocks.extract_key_benefits(data['benefits'])
        formatted_price = content_blocks.format_price_inr(data['price'])
        usage_guide = content_blocks.generate_usage_guide(data['how_to_use'])
        safety_warning = content_blocks.generate_safety_warning(data['side_effects'], data['skin_type'])
        
        # Fill template (Using simple replacement for string placeholders)
        # Note: In a real system, a robust template engine would handle nested replacements better.
        # Here we manually construct the dict based on the template structure to ensure types are correct.
        
        # We start with a deep copy of structure if needed, but here we construct fresh to be safe
        page = PRODUCT_PAGE_TEMPLATE.copy()
        
        # Need to handle nested replacements or reconstruction
        page["meta"]["title"] = page["meta"]["title"].format(**data)
        page["meta"]["description"] = page["meta"]["description"].format(**data)
        
        page["header"]["product_name"] = page["header"]["product_name"].format(**data)
        page["header"]["tagline"] = page["header"]["tagline"].format(**data)
        
        page["details"]["price"] = formatted_price
        page["details"]["available_skin_types"] = data['skin_type']
        page["details"]["ingredients_list"] = data['key_ingredients']
        
        page["benefits_section"]["items"] = benefits_list
        page["usage_section"] = usage_guide
        page["safety_info"] = safety_warning
        
        return page

    def _fill_faq_page(self, data: Dict, questions: List[Dict]) -> Dict:
        page = FAQ_PAGE_TEMPLATE.copy()
        page["title"] = page["title"].format(**data)
        page["faqs"] = questions # Already structured by Strategist
        return page

    def _fill_comparison_page(self, data: Dict, comp_data: Dict) -> Dict:
        page = COMPARISON_PAGE_TEMPLATE.copy()
        
        # Logic for comparison verdicts
        price_verdict = content_blocks.compare_prices(data, comp_data)
        # Simple string comparisons for other fields
        ingredient_verdict = f"{data['product_name']} has {data['key_ingredients']} while {comp_data['name']} has {comp_data['key_ingredients']}."
        suitability_verdict = f"{data['product_name']} is for {data['skin_type']}, {comp_data['name']} is for {comp_data['skin_type']}."
        comparison_summary = f"{data['product_name']} offers concentrated care for {data['skin_type']} skin."

        page["title"] = page["title"].format(product_a_name=data['product_name'], product_b_name=comp_data['name'])
        page["summary"] = comparison_summary
        
        page["comparison_table"]["price_comparison"] = price_verdict
        page["comparison_table"]["ingredient_comparison"] = ingredient_verdict
        page["comparison_table"]["suitability_comparison"] = suitability_verdict
        
        page["products"] = [data, comp_data]
        
        return page
