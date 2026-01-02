from typing import List, Dict, Type
from .agent import BaseAgent
from .messaging import Message

class Orchestrator:
    """
    Manages the lifecycle of agents and the workflow execution.
    Acts as the central message router.
    """
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.workflow_log: List[Message] = []

    def register_agent(self, agent: BaseAgent):
        """Registers an agent with the orchestrator."""
        if agent.name in self.agents:
            raise ValueError(f"Agent {agent.name} already registered.")
        self.agents[agent.name] = agent
        print(f"[Orchestrator] Registered agent: {agent.name}")

    def route_message(self, message: Message):
        """Routes a message from sender to receiver."""
        self.workflow_log.append(message)
        
        # Handle system messages (no specific agent processing)
        if message.receiver in ["Orchestrator", "System"]:
            print(f"[Orchestrator] Received System Message from {message.sender}: {message.message_type}")
            if message.message_type == "WORKFLOW_COMPLETE":
                print(f"[Orchestrator] Workflow completed successfully.")
            return

        if message.receiver not in self.agents:
            raise ValueError(f"Receiver {message.receiver} not found.")
        
        target_agent = self.agents[message.receiver]
        print(f"[Orchestrator] Routing: {message.sender} -> {message.receiver} [{message.message_type}]")
        target_agent.receive(message)
        
        # In a synchronous system, we trigger processing immediately
        response = target_agent.process(message)
        if response:
            self.route_message(response)

    def start_workflow(self, initial_payload: dict, starting_agent_name: str):
        """Initiates the workflow by sending a message to the first agent."""
        initial_message = Message(
            sender="System",
            receiver=starting_agent_name,
            content=initial_payload,
            message_type="TASK_START"
        )
        self.route_message(initial_message)
