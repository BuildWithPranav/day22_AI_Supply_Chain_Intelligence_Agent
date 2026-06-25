import os
import asyncio
from typing import Annotated, TypedDict, List
from langgraph.graph import StateGraph, END
from app.models import SupplyChainState, IntelligenceSignal, CompetitorMove, AlternativeFactory, RiskLevel
from structlog import get_logger

logger = get_logger()

# State definition for LangGraph
class AgentState(TypedDict):
    sc_state: SupplyChainState
    context: List[str]

# --- Nodes ---

async def monitor_global_data(state: AgentState) -> AgentState:
    """
    Step 1: The Global Dragnet
    Fetches port, weather, and news data.
    """
    logger.info("node_start", node="monitor_global_data")
    
    # In production, these would be calls to real MCP servers or APIs
    # e.g., await mcp_client.call_tool("get_port_delays", {"port": "Long Beach"})
    
    mock_signals = [
        IntelligenceSignal(
            source="Shanghai Port Authority",
            signal_type="Congestion",
            impact_score=0.8,
            description="Regional energy rationing causing 15% throughput reduction."
        ),
        IntelligenceSignal(
            source="NOAA",
            signal_type="Weather",
            impact_score=0.4,
            description="Typhoon formation in South China Sea; 48hr window for potential route shifts."
        )
    ]
    
    state["sc_state"].active_risks.extend(mock_signals)
    return state

async def spy_competitors(state: AgentState) -> AgentState:
    """
    Step 2: The Competitor Inventory Spy
    Analyzes customs filings for strategic shifts.
    """
    logger.info("node_start", node="spy_competitors")
    
    # Mock analysis of 'Customs Bill of Lading'
    mock_moves = [
        CompetitorMove(
            competitor_name="Competitor X",
            action="Bulk Stockpiling",
            material_targeted="Lithium-Ion Cells",
            estimated_volume="500,000 units",
            risk_to_user=RiskLevel.HIGH
        )
    ]
    
    state["sc_state"].competitor_insights.extend(mock_moves)
    return state

async def predict_impact(state: AgentState) -> AgentState:
    """
    Step 3: The Black-Swan Predictor
    Calculates disruption probability and simulates impact.
    """
    logger.info("node_start", node="predict_impact")
    
    sc = state["sc_state"]
    # Logic to aggregate signals
    total_impact = sum(s.impact_score for s in sc.active_risks) / len(sc.active_risks) if sc.active_risks else 0
    sc.disruption_probability = min(total_impact * 1.2, 1.0)
    
    sc.impact_analysis = (
        f"Critical risk detected: {sc.disruption_probability*100:.1f}% probability of delay. "
        f"Primary cause: {sc.active_risks[0].description if sc.active_risks else 'Multiple factors'}. "
        f"Competitor activity suggests a market squeeze on {sc.competitor_insights[0].material_targeted}."
    )
    
    return state

async def notify_pivot(state: AgentState) -> AgentState:
    """
    Step 4: The Auto-Pivot Protocol
    Pings Slack and provides alternative suppliers.
    """
    logger.info("node_start", node="notify_pivot")
    
    sc = state["sc_state"]
    
    if sc.disruption_probability > 0.5:
        # Define alternatives - in reality, pull from RAG/Supplier DB
        sc.pivot_options = [
            AlternativeFactory(
                name="Viet-Tech Manufacturing",
                location="Vietnam",
                capacity_status="Available",
                lead_time_days=14,
                rfq_link="https://internal.erp/rfq/102"
            ),
            AlternativeFactory(
                name="Indo-Global Sol",
                location="Indonesia",
                capacity_status="Limited",
                lead_time_days=21,
                rfq_link="https://internal.erp/rfq/105"
            )
        ]
        
        # In production: await slack_client.post_message(channel="#ops", text=sc.impact_analysis)
        sc.slack_notified = True
        logger.info("action_taken", action="slack_notification_sent")

    return state

# --- Graph Construction ---

def create_sc_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("monitor", monitor_global_data)
    workflow.add_node("spy", spy_competitors)
    workflow.add_node("predict", predict_impact)
    workflow.add_node("pivot", notify_pivot)

    workflow.set_entry_point("monitor")
    workflow.add_edge("monitor", "spy")
    workflow.add_edge("spy", "predict")
    workflow.add_edge("predict", "pivot")
    workflow.add_edge("pivot", END)

    return workflow.compile()
