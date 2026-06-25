# 🌍 AI Supply Chain Counter-Intelligence Agent

> **A production-grade AI agent that continuously monitors global supply chain risks, analyzes competitor sourcing strategies, predicts disruptions, and recommends alternative suppliers before operations are affected.**

---

# 📸 Overview

Traditional supply chain monitoring is reactive.

This agent continuously watches global logistics signals, competitor procurement activity, and geopolitical disruptions to identify risks **before** they impact your business.

Instead of discovering delays after shipments stop moving, operations teams receive early warnings, disruption forecasts, and supplier alternatives automatically.

---

# 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                  Operations / Procurement Team               │
│             REST API · FastAPI · Async Endpoints             │
└──────────────────────────┬───────────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────┐
│                    FastAPI Application                       │
│                                                              │
│  POST /run-audit     GET /health                            │
│                                                              │
└──────────────────────────┬───────────────────────────────────┘
                           │
                LangGraph Orchestrator
                           │
     ┌─────────────────────┼─────────────────────┐
     │                     │                     │
     ▼                     ▼                     ▼
Monitor              Competitor Spy       Risk Prediction
Ports                Customs Data         Impact Simulation
Weather              Inventory Signals    Probability Score
News                 Strategic Moves      Delay Forecast
     │                     │                     │
     └─────────────────────┼─────────────────────┘
                           ▼
                 Auto Pivot Recommendation
        Alternative Suppliers + Slack Alert
```

---

# 🤖 How the Pipeline Works

### 1. Monitor Global Signals

The agent continuously monitors logistics intelligence including:

* Port congestion
* Weather disruptions
* Shipping delays
* Global supply chain news

---

### 2. Spy on Competitor Activity

Analyzes public customs and shipment intelligence to detect:

* Inventory stockpiling
* Raw material purchases
* Supply chain shifts
* Strategic sourcing behavior

---

### 3. Predict Business Impact

Combines every signal to estimate:

* Disruption probability
* Delay severity
* Operational impact
* Market pressure

---

### 4. Recommend an Immediate Pivot

When disruption risk exceeds the threshold, the agent:

* Finds alternative factories
* Estimates lead times
* Generates RFQ recommendations
* Sends Slack alerts to operations teams

---

# 📁 Folder Structure

```text
supply-chain-intelligence-agent/
├── app/
│   ├── main.py
│   ├── engine.py
│   ├── models.py
│   ├── tools/
│   └── __init__.py
│
├── .env.example
├── pyproject.toml
├── README.md
```

---

# ⚡ Quick Start

## 1. Clone Repository

```bash
git clone <repo-url>
cd supply-chain-intelligence-agent
```

---

## 2. Configure Environment

```bash
cp .env.example .env
```

Add your API credentials.

---

## 3. Install Dependencies

```bash
uv sync
```

or

```bash
pip install -e .
```

---

## 4. Run

```bash
uv run python -m app.main
```

Server starts at

```
http://localhost:8000
```

---

# 📡 API Reference

| Method | Endpoint     | Description                     |
| ------ | ------------ | ------------------------------- |
| POST   | `/run-audit` | Execute full supply chain audit |
| GET    | `/health`    | Service health check            |

---

# ⚙️ Agent Workflow

```
Global News
      │
      ▼
Port Monitoring
      │
      ▼
Competitor Intelligence
      │
      ▼
Risk Scoring Engine
      │
      ▼
Impact Prediction
      │
      ▼
Alternative Supplier Search
      │
      ▼
Slack Notification
```

---

# 📊 Intelligence Generated

The agent produces:

* Active supply chain risks
* Competitor inventory insights
* Disruption probability
* Operational impact summary
* Alternative supplier recommendations
* Slack notification status

---

# 🔒 Security

* Environment variables stored in `.env`
* Async FastAPI architecture
* Strongly typed Pydantic models
* Stateless API endpoints
* Production-ready logging with Structlog

---

# 🚀 Scaling Path

| Stage      | Upgrade                                                               |
| ---------- | --------------------------------------------------------------------- |
| Now        | Mock logistics signals                                                |
| Production | Live shipping APIs                                                    |
| Enterprise | SAP / Oracle ERP integration                                          |
| Global     | Real-time customs, AIS vessel tracking, Slack, Teams & ERP automation |

---

# 🛠️ Built With

* **FastAPI** — Async API framework
* **LangGraph** — Agent orchestration
* **Pydantic AI** — Structured intelligence
* **Structlog** — Production logging
* **HTTPX** — Async networking
* **Python** — Core application logic

---

# 🎯 Future Roadmap

* Live port intelligence APIs
* AIS vessel tracking
* Supplier risk scoring
* ERP integration (SAP, Oracle)
* Automated RFQ generation
* Predictive inventory planning
* Multi-region disruption forecasting

---

**Day 22/27 — Built by Pranav | IIT Kharagpur · AI Automation Agency**
