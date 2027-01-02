from google import genai #google genai library to interact with gemini models or google's AI services
from google.genai import types#because google provides diff configuration operations for its modules, like the to know the type (is is a document or a query or etc..)

from shero_backend.config.settings import GOOGLE_API_KEY, EMBEDDING_MODEL


def embed_texts(texts, task_type="RETRIEVAL_DOCUMENT"):
    if not GOOGLE_API_KEY:
        raise ValueError("GOOGLE_API_KEY is missing")

    client = genai.Client(api_key=GOOGLE_API_KEY) #this connects the py code to the model

    result = client.models.embed_content(#calling Google's embedding API.
        model=EMBEDDING_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(task_type=task_type)
    )

    return [embedding.values for embedding in result.embeddings]
    #Go through every embedding returned by Google, extract its numerical values, and put them into a list.

def generate_embeddings(chunks):
    return embed_texts([chunk["text"] for chunk in chunks])
    #each chunks consists of text and id, chunks is a dict