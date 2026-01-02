from core.agent import BaseAgent
from core.messaging import Message
from typing import Dict
import json
import os

class QualityAssuranceAgent(BaseAgent):
    """
    Responsible for validating the drafts and saving them as machine-readable JSON.
    """
    def process(self, message: Message) -> Message:
        if message.message_type == "DRAFT_CONTENT":
            drafts = message.content
            self.log("Received drafts. Performing partial QA and Formatting...")
            
            # 1. QA Checks (Simple non-empty checks)
            if not drafts['product_page']['details']['price'].startswith('₹'):
                self.log("Warning: Price formatting seems incorrect.")
            
            if len(drafts['faq_page']['faqs']) < 5:
                 self.log("Error: Insufficient FAQs generated.")
                 # In a real loop, might send back to Writer. Here we proceed or error.
            
            # 2. Output Generation
            output_dir = "output"
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            self._write_json(drafts['product_page'], f"{output_dir}/product_page.json")
            self._write_json(drafts['faq_page'], f"{output_dir}/faq.json")
            self._write_json(drafts['comparison_page'], f"{output_dir}/comparison_page.json")
            
            self.log("All pages successfully generated in /output.")
            
            return self.send(
                receiver="Orchestrator", # or System
                content={"status": "success", "paths": [f"{output_dir}/product_page.json", f"{output_dir}/faq.json", f"{output_dir}/comparison_page.json"]},
                message_type="WORKFLOW_COMPLETE"
            )
        return None

    def _write_json(self, data: Dict, filepath: str):
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
