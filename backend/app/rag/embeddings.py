from langchain_huggingface import HuggingFaceEmbeddings

def embeddings(model_name="all-MiniLM-L6-v2"):

    embeddings = HuggingFaceEmbeddings(
        model = model_name
    )

    return embeddings

