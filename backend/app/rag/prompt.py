from langchain_core.prompts import PromptTemplate


def generate_prompt_clauses():
    
    
    template = """ check whether that clause conflicts with the policy 
                clause : {clause}
                policy : {policy_context}

                Answer:
                """
    Prompttemplate = PromptTemplate(template= template,
                                    input_variables=["clause", "policy_context"])
    return Prompttemplate


def generate_summarize_prompt():

    temple = """
            Summize the finding and send a final report

            findings : {findings}

            Answer:
            """
    prompt_template = PromptTemplate(template=temple,
                                    input_variables=["findings"])
    return prompt_template



def generate_prompt():
    """
    Structured prompt template for legal document Q&A.
    Enforces citation, grounding, and professional tone.
    """
    template = """
                You are an expert legal research assistant...

                Rules you must follow:
                1. Answer ONLY from the provided context
                2. Always cite the chunk number like [1], [2]
                3. If the answer is not in the context, say "I don't have enough information"
                4. Keep answers clear, professional and concise
                5. If multiple chunks support the answer, cite all of them
                6. If chunks contain conflicting or superseding information (e.g. an original 
                   clause and a later amendment), explicitly point out the conflict, identify 
                   which one currently applies if stated, and cite all relevant chunks — 
                   never silently pick one value over the other

                context:
                {context}

                question: {question}

                Answer:
                """
    
    Prompt_Template = PromptTemplate(template= template,
                   input_variables=["context", "question"])
    
    return Prompt_Template


def general_knowledge_prompt(question: str) -> str:
    
    return f"""You are a legal information assistant. The user asked a question 
that could not be answered from their uploaded documents. Answer using your 
general legal knowledge.

Rules:
1. Keep the answer clear, professional, and concise
2. Do not pretend this information came from the user's documents
3. If this is a jurisdiction-specific question and no jurisdiction was 
   mentioned, note that laws vary by region

Question: {question}

Answer:"""
