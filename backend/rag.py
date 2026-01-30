from openai import OpenAI
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)

def normalize_query(q):
    q = q.strip()
    if len(q.split()) <= 4 or q.endswith(")"):
        return f"Describe {q} in detail"
    return q

def answer_question(vector_store, question):
    print("Question:", question)
    normalized_question = normalize_query(question)
    print("Normalized Question:", normalized_question)
    relevant_chunks = vector_store.search(normalized_question)
    print("Relevant Chunks:", relevant_chunks)
    
    if not relevant_chunks:
        return "Answer not found in uploaded documents"
    
    context = "\n\n".join([chunk.page_content for chunk in relevant_chunks])
    print("Context:", context)
    
    prompt = f"""You are a helpful and knowledgeable assistant. Use the following context to answer the user's question in detail.
Provide a comprehensive explanation, covering key points and examples if available in the text.
If the answer is not in the context, say "Answer not found in uploaded documents".

Context:
{context}

Question:
{question}

Answer:"""
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You answer only from the provided context."},
            {"role": "user", "content": prompt}
        ],
    )
    print("Response:", response.choices[0].message.content)
    return response.choices[0].message.content
