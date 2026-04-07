from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to Qdrant
qdrant = QdrantClient("localhost", port=6333)

def process_document(text: str, doc_id: str):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_text(text)

    points = []
    for i, chunk in enumerate(chunks):
        vector = model.encode(chunk).tolist()

        points.append(
            PointStruct(
                id=f"{doc_id}_{i}",
                vector=vector,
                payload={"text": chunk}
            )
        )

    qdrant.upsert(
        collection_name="financial_docs",
        points=points
    )