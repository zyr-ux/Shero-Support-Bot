import chromadb
from collections import defaultdict

#DEFAULTDICT IS USED TO TRACK, LETS SAY THE NUMBER OF CHUNKS.
#IN NORMAL DICTIONARY ADD UP OF NUMBER OF CHUNKS, BRFORE THEIR EXISTANCE WOULD RAISE AN ERROR.
#C=DEFAULTDICT(INT) -- THIS ATRTS THE COUNT FROM 0

from shero_backend.config.settings import CHROMA_DIR, COLLECTION_NAME
#CHROMA_DIR -- WHERE THE CHROMADB STORES ITS PERSISTENT DATA.
#COLLECTION NAME -- THE NAME OF YOUR CHROMADB COLLECTION.

def upsert_chunks(chunks, embeddings, index_dir=CHROMA_DIR, *, replace=False):
    """Store FAQ chunks; optionally remove chunks missing from the new CSV."""
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match")

    client = chromadb.PersistentClient(path=str(index_dir))#This creates a client that stores ChromaDB data on disk.
    collection = client.get_or_create_collection(  #If the collection already exists, open it.If it doesn't exist, create it.
        name=COLLECTION_NAME,
        embedding_function=None,  #chromadb won't be generating the embeddings again, it will just pass the generated embeddings
        configuration={"hnsw": {"space": "cosine"}} #using cosine similarity to calc the similarity between the texts
    ) #opens the faq collection


    counts = defaultdict(int)#dictionary is created to track the chunks
    ids, documents, metadatas = [], [], []
    # set up empty list to organize data for chromadb

    for chunk in chunks:
        faq_id = str(chunk["faq_id"])
        chunk_id = f"{faq_id}_chunk_{counts[faq_id]}" #creating an unique name for this slice like FAQ001_chunk_0
        counts[faq_id] += 1

        ids.append(chunk_id)#adds the unique ID to the ids list
        documents.append(chunk["text"]) #adds the text slice
        metadatas.append({
            "faq_id": faq_id,
            "question": chunk["question"],
            "answer": chunk["answer"]
        })#adding the original FAQ details

    if replace and not ids:  #replace is true and ids id empty list
        raise ValueError("Cannot replace the FAQ index with an empty dataset")   #This prevents an empty dataset from being used in replacement mode.
    if ids:
        collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    if replace:
        old_ids = set(collection.get(include=[])["ids"]) - set(ids)    #only the currently stored IDs in db - the new db's IDs 
        if old_ids:
            collection.delete(ids=list(old_ids))

    return {
        "collection": collection.name,
        "indexed": len(ids),
        "total": collection.count()
    }
#upsert -- insert if 'new', update if already exists