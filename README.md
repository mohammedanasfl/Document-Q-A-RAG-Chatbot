# Document Q&A RAG Chatbot

A simple, beginner-friendly Document Question & Answer chatbot built using Retrieval-Augmented Generation (RAG). This application allows users to upload documents and ask questions about their content using AI-powered natural language processing.

## 🚀 Features

- **Document Upload**: Support for PDF, TXT, and DOCX files
- **Intelligent Q&A**: Ask questions about your uploaded documents
- **RAG Architecture**: Uses FAISS vector store for efficient document retrieval
- **OpenAI Integration**: Powered by OpenAI's GPT models
- **Session Management**: Maintains conversation history per session
- **Modern UI**: Clean React-based frontend interface

## 🏗️ Architecture

- **Backend**: FastAPI (Python)
- **Frontend**: React
- **Vector Store**: FAISS
- **Embeddings**: OpenAI Embeddings
- **LLM**: OpenAI GPT

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- OpenAI API Key

## 🛠️ Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the backend directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

6. Start the FastAPI server:
```bash
uvicorn main:app --reload
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will run on `http://localhost:3000`

## 📖 Usage

1. Open your browser and navigate to `http://localhost:3000`
2. Upload a document (PDF, TXT, or DOCX)
3. Wait for the document to be processed
4. Ask questions about the document content
5. View AI-generated answers based on the document

## 🗂️ Project Structure

```
Document-Q-A-RAG-Chatbot/
├── backend/
│   ├── config.py              # Configuration settings
│   ├── document_loader.py     # Document loading and processing
│   ├── embeddings.py          # OpenAI embeddings integration
│   ├── main.py                # FastAPI application
│   ├── rag.py                 # RAG logic
│   ├── vector_store.py        # FAISS vector store management
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment variables (not tracked)
├── frontend/
│   ├── src/
│   │   └── ...                # React components
│   ├── package.json           # Node dependencies
│   └── ...
├── .gitignore
└── README.md
```

## 🔧 Configuration

### Backend Configuration

Edit `backend/config.py` to customize:
- Chunk size for document splitting
- Chunk overlap
- Model selection
- Temperature settings

### Environment Variables

Required environment variables in `backend/.env`:
- `OPENAI_API_KEY`: Your OpenAI API key

## 🧪 Testing

### Backend Testing

Test the API endpoints using curl or Postman:

```bash
# Upload a document
curl -X POST "http://localhost:8000/upload" \
  -F "file=@path/to/your/document.pdf"

# Ask a question
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this document about?", "session_id": "test-session"}'
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 🐛 Troubleshooting

### Common Issues

1. **FAISS Installation Issues**:
   - Make sure you have the correct version: `pip install faiss-cpu`

2. **OpenAI API Errors**:
   - Verify your API key is correct in the `.env` file
   - Check your OpenAI account has sufficient credits

3. **Port Already in Use**:
   - Backend: Change the port in the uvicorn command: `uvicorn main:app --reload --port 8001`
   - Frontend: Set `PORT=3001` before running `npm start`

## 📧 Contact

For questions or support, please open an issue in the repository.

## 🙏 Acknowledgments

- OpenAI for GPT and Embeddings API
- FAISS for efficient similarity search
- FastAPI for the backend framework
- React for the frontend framework
