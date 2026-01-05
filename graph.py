from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
import json
import agents

class DebateState(TypedDict):
    topic: str
    history: list
    turn_count: int
    verdict: dict

def pro_node(state: DebateState) -> DebateState:
    topic = state["topic"]
    history = state["history"]
    pro_response = agents.get_pro_response(topic, history)
    new_history = history + [f"PRO: {pro_response}"]
    return {
        "history": new_history,
        "turn_count": state["turn_count"] + 1
    }

def con_node(state: DebateState) -> DebateState:
    topic = state["topic"]
    history = state["history"]
    con_response = agents.get_con_response(topic, history)
    new_history = history + [f"CON: {con_response}"]
    return {
        "history": new_history,
        "turn_count": state["turn_count"] + 1
    }

def judge_node(state: DebateState) -> DebateState:
    topic = state["topic"]
    history = state["history"]
    judge_response = agents.get_judge_verdict(topic, history)
    
    try:
        response_text = judge_response.strip()
        start_idx = response_text.find("{")
        end_idx = response_text.rfind("}") + 1
        
        if start_idx != -1 and end_idx > start_idx:
            json_str = response_text[start_idx:end_idx]
            verdict = json.loads(json_str)
        else:
            raise json.JSONDecodeError("No JSON found", response_text, 0)
        
        if not all(key in verdict for key in ["winner", "score_pro", "score_con", "reasoning"]):
            raise ValueError("Missing required keys in verdict")
        
        if verdict["winner"] not in ["PRO", "CON"]:
            verdict["winner"] = "PRO"
        
    except (json.JSONDecodeError, ValueError) as e:
        print(f"Error parsing judge response: {e}")
        print(f"Raw response: {judge_response}")
        verdict = {
            "winner": "PRO",
            "score_pro": 50,
            "score_con": 50,
            "reasoning": "Unable to parse judge response. Default verdict assigned."
        }
    
    return {
        "verdict": verdict
    }

def router(state: DebateState) -> Literal["pro", "con", "judge"]:
    turn_count = state["turn_count"]
    
    if turn_count >= 6:
        return "judge"
    elif turn_count % 2 == 0:
        return "pro"
    else:
        return "con"

def create_debate_graph():
    workflow = StateGraph(DebateState)
    
    workflow.add_node("pro", pro_node)
    workflow.add_node("con", con_node)
    workflow.add_node("judge", judge_node)
    
    workflow.set_entry_point("pro")
    
    workflow.add_conditional_edges(
        "pro",
        router,
        {
            "pro": "pro",
            "con": "con",
            "judge": "judge"
        }
    )
    
    workflow.add_conditional_edges(
        "con",
        router,
        {
            "pro": "pro",
            "con": "con",
            "judge": "judge"
        }
    )
    
    workflow.add_edge("judge", END)
    
    return workflow.compile()

debate_graph = create_debate_graph()
