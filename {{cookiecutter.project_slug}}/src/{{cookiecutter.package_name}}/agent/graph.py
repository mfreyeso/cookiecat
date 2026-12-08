"""Minimal LangGraph workflow starter."""

from __future__ import annotations

from dataclasses import dataclass

from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph


@dataclass
class AgentState:
    """State passed between graph nodes."""

    query: str
    response: str = ""


def respond_node(state: AgentState) -> dict[str, str]:
    """Deterministic starter node that echoes the input query."""
    return {"response": f"Processed: {state.query}"}


def build_graph() -> CompiledStateGraph[AgentState, None, AgentState, AgentState]:
    """Build and compile the starter LangGraph state machine."""
    graph = StateGraph(AgentState)
    graph.add_node("respond", respond_node)
    graph.add_edge(START, "respond")
    graph.add_edge("respond", END)
    return graph.compile()


def run_agent(query: str) -> str:
    """Invoke the starter agent graph and return the final response."""
    compiled = build_graph()
    result = compiled.invoke(AgentState(query=query))
    return str(result["response"])
