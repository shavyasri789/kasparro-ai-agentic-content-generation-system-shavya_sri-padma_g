# Project Documentation

## Problem Statement
The goal is to design and implement a modular agentic automation system that takes product data (e.g., "GlowBoost Vitamin C Serum") and autonomously generates structured, machine-readable content pages (FAQ, Product Page, Comparison Page). The system must use multi-agent workflows, reusable logic blocks, and a template-based generation engine, avoiding monolithic scripts or simple LLM wrappers.

## Solution Overview
The solution is a Python-based multi-agent system where specialized agents (Ingestion, Strategist, Writer, QA) collaborate to transform raw data into final JSON artifacts.
- **Modularity**: Logic is broken down into reusable "blocks" (e.g., `extract_benefits`, `generate_questions`).
- **Orchestration**: A central `Orchestrator` manages the workflow, passing messages between agents in a defined sequence.
- **Templates**: A custom template engine allows dynamic content generation based on defined schemas.

## Scopes & Assumptions
- **Scope**: The system processes the provided "GlowBoost" dataset and generates three specific JSON outputs.
- **Assumptions**: 
    - The input data schema is consistent.
    - No external research is allowed; agents operate strictly on provided data (and necessary creative extrapolation for the "fictional" comparison product).
    - The environment is a standard Python environment.

## System Design

### 1. Architecture: The "Pipeline"
The system follows a sequential pipeline architecture managed by an Orchestrator.
`Raw Data` -> [Data Parser] -> `Internal Model` -> [Strategist] -> `Content Plan` -> [Content Writer] -> `Drafts` -> [QA/Formatter] -> `Final JSON`

### 2. Core Components
- **Agent**: Abstract base class. Each agent has:
    - `process(message)`: Main entry point.
    - `state`: Internal memory/context.
- **Message**: Data class wrapping payload and metadata to pass between agents.
- **Orchestrator**: Defines the graph (DAG) of agents and routes messages.

### 3. Agent Responsibilities
- **DataParserAgent**: Validates raw input and converts it to a structured `Product` object.
- **StrategistAgent**: analyzes the product to:
    - Generate FAQ questions.
    - Define comparison criteria.
    - Outline product page structure.
- **ContentWriterAgent**: expanding the plan into text using "Logic Blocks" and Templates.
- **QualityAssuranceAgent**: Validates the content against the JSON schema and formats the final output.

### 4. Data Structure (Internal)
```python
class Product:
    name: str # e.g. "GlowBoost..."
    attributes: dict # e.g. {price: 699, ...}
```

### 5. Template Engine
Templates are defined as Python dictionaries or JSON files containing "slots" that the Writer agent fills using Logic Blocks.

## Directory Structure
```
/
├── core/               # Framework code (Agent, Orchestrator)
├── agents/             # Agent implementations
├── logic/              # Reusable content logic blocks
├── templates/          # Template definitions
├── data/               # Input data
├── docs/               # Documentation
└── main.py             # Entry point
```
