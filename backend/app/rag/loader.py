from pathlib import Path
from langchain_community.document_loaders import TextLoader, PyMuPDFLoader


def LoaderData(filePath):

    path = Path(filePath)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if(path.suffix == ".pdf"):
        loader = PyMuPDFLoader(path)
    elif(path.suffix == ".txt"):
        loader =  TextLoader(path)
    else:
        raise f"invaild file format or other than pdf and txt"
    documents = loader.load()

    for doc in documents:
        print(doc.metadata.get("page"), doc.metadata.get("total_pages"))
    return documents





