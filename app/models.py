from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from enum import Enum

class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class IntelligenceSignal(BaseModel):
    source: str
    signal_type: str
    impact_score: float = Field(..., ge=0, le=1)
    description: str
    metadata: Dict = {}

class CompetitorMove(BaseModel):
    competitor_name: str
    action: str
    material_targeted: str
    estimated_volume: str
    risk_to_user: RiskLevel

class AlternativeFactory(BaseModel):
    name: str
    location: str
    capacity_status: str
    lead_time_days: int
    rfq_link: str

class SupplyChainState(BaseModel):
    active_risks: List[IntelligenceSignal] = []
    competitor_insights: List[CompetitorMove] = []
    disruption_probability: float = 0.0
    impact_analysis: str = ""
    pivot_options: List[AlternativeFactory] = []
    slack_notified: bool = False
