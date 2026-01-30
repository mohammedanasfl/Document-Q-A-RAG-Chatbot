from langchain_community.vectorstores import FAISS
import config
import os

class VectorStore:
    def __init__(self, embeddings):
        self.embeddings = embeddings
        self.vector_store = None
        self.load_index()
    
    def load_index(self):
        index_file = os.path.join(config.FAISS_INDEX_PATH, "index.faiss")
        if os.path.exists(config.FAISS_INDEX_PATH) and os.path.exists(index_file):
            self.vector_store = FAISS.load_local(
                config.FAISS_INDEX_PATH,
                self.embeddings
            )
    
    def upsert_documents(self, chunks):
        if self.vector_store is None:
                self.vector_store = FAISS.from_documents(chunks, self.embeddings)
        else:
                self.vector_store.add_documents(chunks)

        self.save_index()

    
    def save_index(self):
        if self.vector_store:
            self.vector_store.save_local(config.FAISS_INDEX_PATH)
    
    def search(self, query, k=None):
        if self.vector_store is None:
            return []
        if k is None:
            k = config.TOP_K
        return self.vector_store.similarity_search(query, k=k)
