from langchain_groq import ChatGroq
from rag.prompt import generate_prompt, general_knowledge_prompt
from dotenv import load_dotenv
from fastapi.responses import StreamingResponse

from langchain_core.output_parsers import StrOutputParser
from rag.classifier import classify_general_or_unanswerable
import os, json
load_dotenv()

Groq_API_Key = os.getenv("groq_api_key")
model = os.getenv("groq_model_id")

def ask_llm():

    llm = ChatGroq(
        api_key= Groq_API_Key,
        model= model,
        temperature= 0.7,
        streaming= True
    )

    return llm

def ask_answer(question, relevant_chunks):

    if len(relevant_chunks) > 0 :

        content_parts = []
        citations     = []

        for i, chunk in enumerate(relevant_chunks):
            content_parts.append(f"[{i+1}] {chunk.page_content}")
            citations.append({
                "chunk_number": i + 1,
                "source": chunk.metadata.get("source", "Unknown"),
                "page"  : chunk.metadata.get("page", "N/A")
            })

        context = "\n\n".join(content_parts)

        print(f"relvant chunk :{content_parts}")
        prompt_template = generate_prompt()
        llm = ask_llm()

        # Step 1 — get full answer for audit log
        chain  = prompt_template | llm | StrOutputParser()
        answer = chain.invoke({
            "context" : context,
            "question": question
        })
        # answer is now a plain string ✅

        # Step 2 — streaming response for frontend
        def generate():
            prompt = prompt_template.format(
                context =context,
                question=question
            )
            for chunk in llm.stream(prompt):
                token = chunk.content
                if token:
                    yield f"data: {json.dumps({'token': token})}\n\n"

            yield f"data: {json.dumps({'citations': citations, 'done': True})}\n\n"

        streaming = StreamingResponse(
            generate(),
            media_type="text/event-stream"
        )

        # Step 3 — return BOTH streaming response AND answer dict
        answer_dict = {
            "answer"   : answer,       # ✅ plain string wrapped in dict
            "citations": citations
        }

        return streaming, answer_dict

    else :
        classifier = classify_general_or_unanswerable(question)

        if(classifier == "GENERAL"):
            llm = ask_llm()
            raw_answer = llm.invoke(general_knowledge_prompt(question)).content
            final_answer = (
            f"⚠️ Based on general legal knowledge (not from your uploaded documents):\n\n"
            f"{raw_answer}\n\n"
            f"*This is general information only — please consult a qualified "
            f"lawyer for advice specific to your situation.*"
        )
        else:
            final_answer = "I don't have enough information to answer this."
             # Build a fake "streaming" response so frontend code doesn't break
        def generate():
            yield f"data: {json.dumps({'token': final_answer})}\n\n"
            yield f"data: {json.dumps({'citations': [], 'done': True})}\n\n"

        streaming = StreamingResponse(generate(), media_type="text/event-stream")
        answer_dict = {
            "answer": final_answer,
            "citations": []
        }

        return streaming, answer_dict

       



    





