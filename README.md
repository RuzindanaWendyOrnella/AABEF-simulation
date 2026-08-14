# IDrobe — Autonomous Business Enabler Agent Demo

A fully-contained autonomous agent that demonstrates a startup business enabler using IDrobe (a wardrobe management company) as a case study. The agent performs autonomous inventory management, outfit recommendations, and business development tasks (MVP preparation, investor outreach, partnership development, R&D planning) using provenance tracking and audit logging.

**Architecture**: Sense-Plan-Act loop with Business Model Canvas task generation, nearest-neighbor outfit recommender, and comprehensive provenance + audit trails.

## Quickstart

### 1. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r C:\agentic_idrobe\requirements.txt
```

### 2. (Optional) Download Wardrobe Dataset

To use real image data, download the Kaggle Wardrobe Vision Dataset:

```bash
# With Kaggle CLI (after setup):
kaggle datasets download -d freshersstaff/wardrobe-vision-dataset
unzip wardrobe-vision-dataset.zip

# Or manually download from: https://www.kaggle.com/datasets/freshersstaff/wardrobe-vision-dataset
# and place the archive (or extracted folder) in C:\Users\woor20\Downloads
```

### 3. Run the Agent

```bash
python C:\agentic_idrobe\main.py
```

The agent will:
- Ingest inventory from a local Kaggle archive or metadata file.
- Execute autonomous business and wardrobe tasks (5 steps by default).
- Log all actions to audit and provenance trails.

### 4. View Results

**Logs and exports** are written to:
- `C:\agentic_idrobe\logs\audit.jsonl` — All autonomous actions
- `C:\agentic_idrobe\logs\provenance.jsonl` — Inventory ingestion provenance
- `C:\agentic_idrobe\logs\agent.log` — Human-readable agent logs
- `C:\agentic_idrobe\exports\inventory.csv` — Inventory snapshot (if exported)

### 5. (Optional) Web Dashboard

Launch a lightweight Flask-based dashboard to inspect provenance and audit logs in real time:

```bash
python -c "from idrobe_agent.web_ui import run_server; run_server()"
```

Then open http://127.0.0.1:5000 in your browser.

### 6. (Optional) Jupyter Notebook Exploration

Open and run the interactive notebook to explore agent decisions, recommendations, and audit trails:

```bash
jupyter notebook C:\agentic_idrobe\demo_notebook.ipynb
```

## Project Structure

```
C:\agentic_idrobe\
├── idrobe_agent/
│   ├── __init__.py
│   ├── agent.py             # Agent loop (sense-plan-act), Planner, Executor
│   ├── bmc.py               # Business Model Canvas task generator
│   ├── recommender.py       # Nearest-neighbor outfit recommender
│   ├── image_processor.py   # Pillow-based image metadata extraction
│   ├── idrobe_simulator.py  # Wardrobe inventory + business service simulator
│   ├── provenance.py        # Provenance store and export
│   ├── utils.py             # Logging and audit utilities
│   └── web_ui.py            # Flask dashboard for logs/provenance
├── main.py                  # Demo entrypoint
├── demo_notebook.ipynb      # Jupyter notebook for exploration
├── architecture.md          # Design notes
├── requirements.txt         # Python dependencies
└── logs/                    # Auto-created at runtime
    ├── audit.jsonl
    ├── provenance.jsonl
    └── agent.log
```

## Key Features

### 1. **Fully Autonomous Agent**
- Continuous sense-plan-act loop with reactive task generation.
- Business Model Canvas integration to generate MVP, funding, partnership, and R&D tasks.
- Autonomous execution with zero human intervention.

### 2. **Provenance & Audit Trails**
- Every inventory item records its source (archive filename, metadata ingest, etc.).
- All autonomous actions (outreach, pitch prep, marketing, etc.) are audited with timestamps.
- Export to CSV/JSON for compliance and analysis.

### 3. **Intelligent Recommendations**
- Nearest-neighbor outfit recommender based on color harmony and tags.
- Occasion-aware suggestions (casual, formal, evening).
- Scores and item details for each recommendation.

### 4. **Image Inspection** (with Pillow)
- Extract dominant colors from actual wardrobe images.
- Map colors to human-readable names (red, blue, green, etc.).
- Integrate with recommender for smarter outfit pairing.

### 5. **Web Dashboard & Notebook**
- Real-time Flask dashboard to inspect audit and provenance logs.
- Jupyter notebook for deep exploration: recommendations, business actions, exports.
- JSON API endpoints for programmatic access.

## Use Cases & Business Model Canvas Mapping

**MVP (Minimum Viable Product)**
- Agent prepares and manages a pitch deck autonomously.
- Simulates dataset ingestion and basic wardrobe curation.

**Funding & Partnerships**
- Agent autonomously reaches out to investors and potential partners.
- Logs all outreach with timestamps and contact details for human follow-up.

**R&D & Continuous Improvement**
- Agent creates research plans (e.g., "build a recommendation model").
- Tracks data collection and model development pipelines.

**Operations & Marketing**
- Autonomous inventory ingestion from multiple sources (archives, metadata, APIs).
- Dynamic marketing message generation for customer segments.

## Safety & Governance

Current implementation is a **research/demo prototype**. For production use, add:

1. **Human-in-the-loop approval** for critical actions (outreach, pricing, fulfillment).
2. **Rate limits** on marketing and external API calls.
3. **Role-based access control** for different agent capabilities.
4. **Cost tracking** and budget guardrails.
5. **Drift detection** to alert if agent behavior changes unexpectedly.

## Example Output

```
Starting IDrobe autonomous demo (5 steps)

[agent log]
Ingested 5 items from metadata

Step 1 result: {'task': 'ingest_inventory', 'result': {'status': 'ok', 'added': 3}}
Step 2 result: {'task': 'suggest_outfit', 'result': {'status': 'ok', 'suggestion': [...]}}
Step 3 result: {'task': 'prepare_pitch', 'result': {'status': 'ok', 'pitch': {'title': 'IDrobe MVP Pitch', 'type': 'MVP', 'slides': 8}}}
Step 4 result: {'task': 'reach_out_investors', 'result': {'status': 'ok', 'results': [{'contact': 'investorA@example.com', 'status': 'emailed'}, ...]}}
Step 5 result: {'task': 'create_research_plan', 'result': {'status': 'ok', 'plan': {'focus': 'recommendation_model', 'milestones': [...]}}}
```

Check `logs/audit.jsonl` for detailed action records.

## Extensions & Future Work

- **Real API integration**: Connect to actual wardrobe DBs, email services, Slack, etc.
- **Multi-agent coordination**: Scale to multiple specialized agents (inventory, marketing, finance).
- **Learning & adaptation**: Use agent feedback to refine task generation and recommendations.
- **Simulation & forecasting**: Predict inventory needs, demand, and business KPIs.
- **Privacy & data governance**: Add differential privacy, data minimization, and compliance checks.

## References

- Business Model Canvas: https://en.wikipedia.org/wiki/Business_Model_Canvas
- Autonomous Agents research: https://arxiv.org/abs/2308.08155 (Yoyo et al., 2023)
- IDrobe (sample case): A wardrobe management startup enabling style automation and personalization.


