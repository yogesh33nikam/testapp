```markdown
# Python Multi-Agent Summarization System

## 1. Project Overview

This project implements a modular, Python-based multi-agent system for high-quality text summarization. The system orchestrates several specialized agents to ensure input validation, summary generation, quality assessment, and output formatting, all under the supervision of a dedicated supervisor agent. The design ensures clarity, modularity, and extensibility for enterprise text processing pipelines.

---

## 2. Architecture Overview

The architecture follows a hierarchical, supervisor-utility agent model:

- **StandaloneSummarizerSupervisor (Supervisor Agent)**  
  Orchestrates the workflow, delegating tasks to specialized utility agents and ensuring smooth, high-quality summarization from input validation to delivery.

    - **InputTextValidator**  
      Checks and sanitizes incoming text for validity and formatting.

    - **Summarizer Agent S1**  
      Generates concise summaries using advanced text analysis.

    - **SummaryQualityAssessor**  
      Evaluates the quality and compliance of the generated summaries.

    - **SummaryFormatter**  
      Formats and standardizes summaries for final delivery.

Each agent is implemented as a modular Python service, communicating via well-defined protocols.

---

## 3. Agents & Tools Description

The system uses the following agent and tool hierarchy:

### StandaloneSummarizerSupervisor  
*Supervises the entire workflow, delegates tasks, and ensures agents work cohesively.*

- **Description:**  
  Oversees the workflow of Summarizer Agent S1, ensuring input is validated, summaries are generated and checked, and outputs are delivered according to specification.

- **Key Skills:**  
  - Workflow supervision
  - Task delegation
  - Input validation oversight
  - Output verification
  - Agent activation

#### ├── InputTextValidator  
*Validates and sanitizes input text before summarization.*

  - **Description:**  
    Ensures all input texts for summarization are valid, well-formatted, and free of errors before processing.

  - **Key Skills:**  
    - Text input validation
    - Input formatting
    - Text error detection

  - **Tools:**  
    *No specific tools are detailed for this agent in the provided scripts.*

#### ├── Summarizer Agent S1  
*Generates concise, contextually relevant summaries under 100 words.*

  - **Description:**  
    Specializes in summarizing input text, extracting key information, and producing a brief, clear summary.

  - **Key Skills:**  
    - Text summarization

  - **Tools:**  

    - `summarize_text(input_text: str) -> summary: str`  
      *Generates a concise summary (under 100 words) from the given input text. The tool analyzes the input text, identifies the main ideas and supporting details, and condenses the content into a brief, clear, and contextually relevant summary without exceeding 100 words.*

#### ├── SummaryQualityAssessor  
*Assesses and verifies summary quality before delivery.*

  - **Description:**  
    Evaluates generated summaries for clarity, accuracy, compliance, and adherence to requirements.

  - **Key Skills:**  
    - Summary quality assessment
    - Accuracy verification
    - Compliance checking

  - **Tools:**  
    *No specific tool implementations provided in the scripts, but references to `evaluate_summary` and `measure_word_count` are present in the agent prompt.*

#### ├── SummaryFormatter  
*Formats and standardizes summaries for client-ready output.*

  - **Description:**  
    Formats, standardizes, and validates summary outputs for readability, consistency, and adherence to client specifications prior to delivery.

  - **Key Skills:**  
    - Summary formatting
    - Standardization
    - Specification validation

  - **Tools:**  
    *No specific tool implementations provided in the scripts, but references to `format_text` and `apply_template` are present in the agent prompt.*

---

## 4. Workflow Execution Flow

1. **Input Reception Stage**
    - **Agent:** InputTextValidator (via Supervisor)
    - **Action:** Receives and validates user or agent input text.

2. **Summarization Stage**
    - **Agent:** Summarizer Agent S1 (via Supervisor)
    - **Action:** Processes validated input and generates a summary under 100 words using the `summarize_text` tool.

3. **Quality Assessment Stage**
    - **Agent:** SummaryQualityAssessor (via Supervisor)
    - **Action:** Assesses the generated summary for clarity, compliance, and accuracy.

4. **Formatting Stage**
    - **Agent:** SummaryFormatter (via Supervisor)
    - **Action:** Formats and standardizes the summary for final delivery.

5. **Output Delivery Stage**
    - **Agent:** Supervisor
    - **Action:** Returns the final summary to the user or downstream agent.

*Branching Logic:*  
- If input text is provided, the workflow proceeds as above.  
- If not, the system waits for valid input; no additional branches.

---

## 5. Folder Structure

```
project_root/
│
├── inputtextvalidator.py         # InputTextValidator agent script
├── summaryqualityassessor.py     # SummaryQualityAssessor agent script
├── summaryformatter.py           # SummaryFormatter agent script
├── standalonesummarizersupervisor.py # Supervisor agent script
├── instructions.txt              # Workflow instructions for supervisor agent
├── summarize_text_tool.py        # Summarizer Agent S1 tool implementation (from provided code)
├── requirements.txt              # Python dependencies (not shown, to be created as needed)
└── ...                           # (Additional files or configs as required)
```

---

## 6. How to Run

1. **Install Dependencies**

   Make sure you have Python 3.8+ and install the required packages:
   ```
   pip install -r requirements.txt
   ```

2. **Set Environment Variables**

   Configure `.env` with necessary API keys (e.g., for Azure OpenAI), endpoints, and MCP configuration as used in the scripts.

3. **Start Agents**

   For each agent, run its script in a separate terminal:
   ```bash
   python inputtextvalidator.py
   python summaryqualityassessor.py
   python summaryformatter.py
   python standalonesummarizersupervisor.py
   ```
   (Optionally specify ports as script arguments.)

4. **Send Requests**

   Interact with the system via the Supervisor's API endpoint, or use provided A2A-compatible interfaces.

---

## 7. Notes / Constraints

- **No Agents or Tools Invented:**  
  All agents and tools are strictly as defined in the provided requirements and scripts. No additional logic is assumed.
- **Agent Independence:**  
  Each agent runs independently and communicates per supervisor delegation.
- **Input/Output Modes:**  
  Most agents accept and return text; some may support additional formats (see agent card definitions).
- **Tool Descriptions:**  
  All tool descriptions are taken directly from the provided tool builder input and not inferred.
- **Configuration:**  
  Ensure `.env` and MCP configuration files are present and correct for API/model access.
- **Ports:**  
  Default ports are set to 8007; override as needed per script.
- **Extensibility:**  
  The system is designed for modular expansion; add agents or tools as required for future workflows.

---

*For further details on agent skills, see the class and function docstrings within each script.*
```