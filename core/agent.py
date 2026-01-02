from abc import ABC, abstractmethod
from typing import Any, Dict, List
from .messaging import Message

class BaseAgent(ABC):
    """
    Abstract Base Class for all agents in the system.
    Enforces a standard interface for message processing.
    """
    def __init__(self, name: str):
        self.name = name
        self.inbox: List[Message] = []
        self.outbox: List[Message] = []

    @abstractmethod
    def process(self, message: Message) -> Message:
        """
        Process an incoming message and return a response/result.
        Must be implemented by concrete agents.
        """
        pass

    def receive(self, message: Message):
        """Add a message to the inbox."""
        self.inbox.append(message)

    def send(self, receiver: str, content: Any, message_type: str = "INFO", metadata: Dict = None) -> Message:
        """Create and queue a message to be sent."""
        if metadata is None:
            metadata = {}
        
        msg = Message(
            sender=self.name,
            receiver=receiver,
            content=content,
            message_type=message_type,
            metadata=metadata
        )
        self.outbox.append(msg)
        return msg
    
    def log(self, text: str):
        """Simple internal logging"""
        print(f"[{self.name}] {text}")
