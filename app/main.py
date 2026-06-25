import uvicorn
from fastapi import FastAPI, HTTPException
from app.models import SupplyChainState
from app.engine import create_sc_graph, AgentState
import uuid

app = FastAPI(title="ARIA Supply Chain Counter-Intelligence Agent")

# Compile the graph
sc_agent = create_sc_graph()

@app.post("/run-audit", response_model=SupplyChainState)
async def run_supply_chain_audit():
    """
    Triggers a full global supply chain audit.
    """
    try:
        # Initialize state
        initial_state: AgentState = {
            "sc_state": SupplyChainState(),
            "context": []
        }
        
        # Execute graph
        final_state = await sc_agent.ainvoke(initial_state)
        
        return final_state["sc_state"]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "operational"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
