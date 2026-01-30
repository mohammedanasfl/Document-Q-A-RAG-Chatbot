from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
import config
import os

def view_faiss_contents():
    if not os.path.exists(config.FAISS_INDEX_PATH):
        print("FAISS index not found")
        return

    embeddings = OpenAIEmbeddings(openai_api_key=config.OPENAI_API_KEY)

    db = FAISS.load_local(
        config.FAISS_INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    docs = db.docstore._dict.values()

    print(f"\nTotal chunks stored: {len(docs)}\n")

    for i, doc in enumerate(docs, 1):
        content = doc.page_content
        chunk_size = len(content)

        print("=" * 60)
        print(f"CHUNK {i}")
        print("=" * 60)

        if doc.metadata:
            print("Metadata:")
            for k, v in doc.metadata.items():
                print(f"  {k}: {v}")

        print(f"\nChunk size: {chunk_size} characters")

        print("\nContent:")
        print(content[:600])

        if chunk_size > 600:
            print("... (truncated)")
        print()

if __name__ == "__main__":
    view_faiss_contents()
