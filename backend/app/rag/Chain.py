from langgraph.graph import StateGraph, END
from rag.store_vector import load_the_vector
from rag.Relavant_chuck import relevant_chunk
from rag.LLM import ask_answer, ask_llm
from typing import TypedDict
from rag.prompt import generate_prompt_clauses, generate_summarize_prompt, general_knowledge_prompt
from langchain_core.output_parsers import StrOutputParser

from fastapi.responses import StreamingResponse
from rag.classifier import classify_general_or_unanswerable

import json

class LegalAnalysisState(TypedDict):
    question: str
    document_id: str
    clauses: list
    findings: list
    final_report: str


def extract_clauses(state: LegalAnalysisState) -> dict:

    vector_store = load_the_vector()

    #vector_store.delete(where={"source": "uploads\\sample_test_policy.pdf"})
    chunks = relevant_chunk(vector_store, state["question"] , top_k=1)
    chunks_text = [c.page_content for c in chunks]
    return {"clauses" : chunks_text}

def route_after_extract(state: LegalAnalysisState) -> str:
    if len(state["clauses"]) == 0:
        return "general_or_unanswerable"  # ← must match the key in add_conditional_edges
    return "analyze"


def analyze_Clauses(state: LegalAnalysisState) -> dict:

    clauses  = state["clauses"]
    finding =[]
    vector_store = load_the_vector()

    llm = ask_llm()
    prompt_template = generate_prompt_clauses()
    for clause  in clauses:
        policy_context = relevant_chunk(vector_store, clause , top_k= 5)
        policy_text = "\n\n".join([c.page_content for c in policy_context])
        chain = prompt_template | llm | StrOutputParser() 
        answer = chain.invoke({
        "clause": clause ,
        "policy_context": policy_text})
        finding.append({
            "clause" : clause,
            "answer" : answer
        })
    return {"findings" : finding}


def route_after_finding(state : LegalAnalysisState) -> dict :

    if len(state["findings"]) == 0:
        return "No_findings"
    return "summarize"



def summarize_findings(state : LegalAnalysisState)-> dict :

    findings = state["findings"]

    llm = ask_llm()
    prompt_template = generate_summarize_prompt()
    chain = prompt_template | llm | StrOutputParser()
    answer = chain.invoke({"findings" : findings})

    return {"final_report": answer}

    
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


    #return result1;
    #result, answer = ask_answer(question, result1)


    # # Step 4: Display answer
    # print("\n" + "="*50)
    # print("ANSWER:")
    # print("="*50)
    # #print(result["answer"])

    # # Step 5: Display citations
    # print("\n" + "="*50)
    # print("SOURCES:")
    # print("="*50)
    # for cite in result["citations"]:
    #     print(f"[File : {cite.get('source')}]")
    #     print(f"[Page : {cite.get('page')}]")
    #     print()

    return result1["final_report"]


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


graph = StateGraph(LegalAnalysisState)



graph.add_node("extract", extract_clauses)
graph.add_node("analyze", analyze_Clauses)
graph.add_node("summarize", summarize_findings)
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