from core.agent import BaseAgent
from core.messaging import Message
from typing import Dict, Any

class DataParserAgent(BaseAgent):
    """
    Responsible for parsing, validating, and structuring the raw input data.
    """
    def process(self, message: Message) -> Message:
        if message.message_type == "TASK_START":
            raw_data = message.content
            self.log("Received raw data. validating...")
            
            try:
                print(f"DEBUG: Processing keys: {list(raw_data.keys())}")
                processed_data = self._validate_and_structure(raw_data)
                self.log("Data validation successful.")
                
                # Output the structured data to the next agent (Strategist)
                return self.send(
                    receiver="StrategistAgent",
                    content=processed_data,
                    message_type="DATA_PROCESSED"
                )
            except ValueError as e:
                print(f"DEBUG: Validation Error: {e}")
                self.log(f"Validation failed: {e}")
                return self.send(
                    receiver="Orchestrator",
                    content={"error": str(e)},
                    message_type="ERROR"
                )
        return None

    def _validate_and_structure(self, data: Dict[str, Any]) -> Dict[str, Any]:
        required_fields = ["Product Name", "Concentration", "Skin Type", "Key Ingredients", "Benefits", "How to Use", "Price", "Side Effects"]
        
        cleaned_data = {}
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
            cleaned_data[field.lower().replace(" ", "_")] = data[field] # normalize keys
        
        # Additional cleanup if needed (e.g. price type conversion which we trust is likely int or string here, but let's be safe)
        if isinstance(cleaned_data['price'], str):
             # Remove currency symbol if present
             cleaned_data['price'] = int(''.join(filter(str.isdigit, cleaned_data['price'])))

        return cleaned_data
