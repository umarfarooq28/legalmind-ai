from langchain_text_splitters import RecursiveCharacterTextSplitter


def Chunker(documents, chunk_size=512, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        separators=["\n\d+\.\s", "\n\n", "\n", "."],
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        is_separator_regex=True
        
    )
    chucks = splitter.split_documents(documents)

    for i, chunk in enumerate(chucks):
        print(f"[{i+1}] {chunk.metadata}")

    return chucks

