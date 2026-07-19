
from rag.store_vector import load_the_vector
from rag.Relavant_chuck import relevant_chunk
from langgraph.graph import StateGraph, END 

from rag.prompt import generate_prompt_clauses, generate_summarize_prompt, general_knowledge_prompt
from rag.LLM import ask_llm
from fastapi.responses import StreamingResponse
from langchain_core.output_parsers import StrOutputParser
from rag.classifier import classify_general_or_unanswerable
from typing import TypedDict
import json

class LegalAnalysisState(TypedDict):
    Document_ID : int
    question : str
    clauses : list
    findings : list
    final_report : str


class ExtractorAgent:

    def __init__(self):
        self.role = "Legal Clause Extractor"
        self.tools = [load_the_vector,relevant_chunk]


    def run(self,state: LegalAnalysisState) -> dict:
        vector_store  = load_the_vector()
        chunks = relevant_chunk(vector_store, state["question"],top_k=10) 
        chunks_text = [c.page_content for c in chunks]
        return {"clauses": chunks_text} 
    


class AnalaysisAgent:

    def __init__(self):
        self.role = "Legal Analysis clause"
        self.tools = [ask_llm, load_the_vector, generate_prompt_clauses, relevant_chunk]

    def run(self, state: LegalAnalysisState) -> dict:
        
        clauses = state["clauses"]
        findings = []
        vector_store = load_the_vector()

        prompt_template = generate_prompt_clauses()

        llm = ask_llm()

        for clause in clauses:

            policy_context = relevant_chunk(vector_store, clause, top_k=5)
            policy_text = "\n\n".join([policy.page_content  for policy in policy_context])

            chain = prompt_template | llm | StrOutputParser()

            answer = chain.invoke(
                {
                    "clause" : clause,
                    "policy_context" : policy_text
                })
            
            findings.append({
            "clause" : clause,
            "answer" : answer
            })

        return {"findings": findings}
    
class SummarizeAgent:

    def __init__(self):
        self.role = "Summarize Anlaysis Clause"
        self.tools = [ask_llm, generate_prompt_clauses]
    
    def run(self, state : LegalAnalysisState) -> dict:

        findings = state["findings"]

        llm = ask_llm()

        prompt_template = generate_summarize_prompt()

        chain = prompt_template | llm | StrOutputParser() 

        final_report = chain.invoke({
            "findings" : findings
        })

        return {"final_report": final_report}
    
def handle_general(state: LegalAnalysisState) -> dict:

    print("[DEBUG] handle_general fired")  # ← add this
    classifier = classify_general_or_unanswerable(state["question"])
    print(f"[DEBUG] classifier result: {classifier}")
    if classifier == "GENERAL":
        llm = ask_llm()
        raw = llm.invoke(general_knowledge_prompt(state["question"])).content
        report = (
            f"⚠️ Based on general legal knowledge (not from your uploaded documents):\n\n"
            f"{raw}\n\n"
            f"*Please consult a qualified lawyer for advice specific to your situation.*"
        )
    else:
        report = "I don't have enough information to answer this."
    return {"final_report": report}


def route_after_extract(state: LegalAnalysisState) -> str:
    print(f"[DEBUG] route_after_extract clauses count: {len(state['clauses'])}")
    print(f"[DEBUG] clauses content: {state['clauses']}")
    if len(state["clauses"]) == 0:
        return "general_or_unanswerable"  # ← must match the key in add_conditional_edges
    return "analyze"

def route_after_finding(state: LegalAnalysisState) -> str:
    if(len(state["findings"])==0):
        return "No_findings"
    return "summarize"

def query(question, top_k):

    result1 = app.invoke({
        "question": question,
        "clauses": [],
        "findings": [],
        "final_report": ""
    })
    final_report = result1["final_report"]

    def generate():
        yield f"data: {json.dumps({'token': final_report})}\n\n"
        yield f"data: {json.dumps({'citations': [], 'done': True})}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream"), {
        "answer": final_report,
        "citations": []
    }
    

graph = StateGraph(LegalAnalysisState)


extract = ExtractorAgent()
analyze =  AnalaysisAgent()
summarize = SummarizeAgent()


graph.add_node("extract", extract.run)
graph.add_node("analyze", analyze.run)
graph.add_node("summarize", summarize.run)
graph.add_node("general_or_unanswerable", handle_general)

graph.set_entry_point("extract")

graph.add_conditional_edges("extract", route_after_extract, {
    "analyze": "analyze",
    "general_or_unanswerable": "general_or_unanswerable"
})
graph.add_conditional_edges("analyze", route_after_finding,{
    "summarize" : "summarize",
    "No_findings" :END

})

graph.add_edge("general_or_unanswerable", END)
graph.add_edge("summarize", END)

app = graph.compile()