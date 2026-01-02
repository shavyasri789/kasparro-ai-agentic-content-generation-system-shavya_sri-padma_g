from dataclasses import dataclass, field
from typing import Any, Dict, Optional
import uuid

@dataclass
class Message:
    """
    Standardized envelope for inter-agent communication.
    """
    sender: str
    receiver: str
    content: Any  # Checkpoint data, partial result, or final artifact
    message_type: str = "INFO" # INFO, TASK, RESULT, ERROR
    metadata: Dict[str, Any] = field(default_factory=dict)
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "sender": self.sender,
            "receiver": self.receiver,
            "content": self.content,
            "message_type": self.message_type,
            "metadata": self.metadata
        }
