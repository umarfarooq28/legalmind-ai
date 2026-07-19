


def relevant_chunk(vectorstore, question, top_k):
    
    results = vectorstore.similarity_search_with_score(question, k=6)
    print(f"[Retrieval] Retrieved {len(results)} chunks")

    for chunk, score in results:
        print(f"Score: {score} | Source: {chunk.metadata.get('source')} | Page: {chunk.metadata.get('page')}")
        print(f"Content: {chunk.page_content[:150]}")
        print("---")

    DISTANCE_THRESHOLD = 1.2  # tune this based on more testing
    relevant_chunks = [chunk for chunk, score in results if score <= DISTANCE_THRESHOLD]

    return relevant_chunks

