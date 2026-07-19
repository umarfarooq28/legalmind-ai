from rag.loader import LoaderData
from rag.Chunker import Chunker
from rag.store_vector import Vector_store



# Before - synchronous, blocks http collection 
def ingest(filePath : str):

    documents = LoaderData(filePath)

    

    print(len(documents))
    chucks = Chunker(documents) #1s

    vectors = Vector_store(chucks) #12s
    print(f"ingestation is completed :{filePath}") #15s 

