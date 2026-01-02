# Kasparro Agentic Content Generation System

A modular, multi-agent automation system designed to autonomously generate structured content pages (FAQ, Product, Comparison) from raw product data.

## 🧠 Architectural Principles

This project is built upon three core agentic design pillars:

### 1. Clear Separation of Agent Responsibilities
Each agent in the system has a single, strictly defined role with no hidden global state.
- **DataParserAgent**: Exclusively handles input validation and schema normalization.
- **StrategistAgent**: Responsible solely for "thinking" (generating questions, comparison strategies) without executing the writing.
- **ContentWriterAgent**: Pure execution of content generation based on plans and templates.
- **QualityAssuranceAgent**: Validates final outputs against strict JSON schemas.

### 2. Dynamic Agent Interaction & Coordination
Agents do not call each other directly. All coordination is handled through a dynamic usage of the **Orchestrator** and **Message** passing pattern.
- Agents emit standard `Message` objects.
- The `Orchestrator` routes messages based on metadata, allowing for flexible workflows that can be reconfigured without changing agent logic.

### 3. Agent Autonomy vs. Static Control Flow
The system avoids rigid, linear scripting. Agents strictly control the flow of execution:
- Agents decide *next steps* by specifying the receiver of their messages.
- Error handling and retries are managed autonomously by agents sending specific signal messages (e.g., `ERROR` or `TASK_COMPLETE`) rather than a master script dictating every move.

## 📂 Project Structure

```
├── core/               # Framework (Agent, Orchestrator, Message)
├── agents/             # Concrete Agent Implementations
├── logic/              # Reusable Content Transformation Blocks
├── templates/          # Structured Output Templates
├── dashboard/          # Web Visualization UI
├── data/               # Input Data
└── output/             # Generated JSON Artifacts
```

## 🚀 How to Run

1.  **Install Python 3.8+**
2.  **Run the System**:
    ```bash
    python main.py
    ```
    This will:
    - Parse the input data.
    - Orchestrate the agent workflow.
    - Generate JSON files in `output/`.
    - Automatically launch the **Web Dashboard** to view results.
