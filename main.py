import json
from core.orchestrator import Orchestrator
from agents.data_parser import DataParserAgent
from agents.strategist import StrategistAgent
from agents.content_writer import ContentWriterAgent
from agents.qa import QualityAssuranceAgent

def main():
    print("Initializing Agentic Content Generation System...")
    
    # 1. Initialize Orchestrator
    orchestrator = Orchestrator()
    
    # 2. Initialize Agents
    parser = DataParserAgent("DataParserAgent")
    strategist = StrategistAgent("StrategistAgent")
    writer = ContentWriterAgent("ContentWriterAgent")
    qa = QualityAssuranceAgent("QualityAssuranceAgent")
    
    # 3. Register Agents
    orchestrator.register_agent(parser)
    orchestrator.register_agent(strategist)
    orchestrator.register_agent(writer)
    orchestrator.register_agent(qa)
    
    # 4. Load Data
    with open("data/input.json", "r", encoding='utf-8') as f:
        raw_data = json.load(f)
        
    # 5. Start Workflow
    # The pipeline is: Parser -> Strategist -> Writer -> QA
    print("\n--- Starting Workflow ---\n")
    orchestrator.start_workflow(
        initial_payload=raw_data,
        starting_agent_name="DataParserAgent"
    )
    print("\n--- Workflow Complete ---")
    
    # 6. Launch Dashboard
    print("\n--- Launching Dashboard ---")
    import start_dashboard
    start_dashboard.start_server()

if __name__ == "__main__":
    main()
