import React from 'react';
import Upload from './components/Upload';
import Chat from './components/Chat';

function App() {
    return (
        <div style={styles.app}>
            <header style={styles.header}>
                <h1 style={styles.headerTitle}>Document Q&A RAG Chatbot</h1>
            </header>
            <Upload />
            <Chat />
        </div>
    );
}

const styles = {
    app: {
        fontFamily: 'Arial, sans-serif',
        minHeight: '100vh',
        backgroundColor: '#fff',
    },
    header: {
        backgroundColor: '#282c34',
        padding: '20px',
        color: 'white',
        textAlign: 'center',
    },
    headerTitle: {
        margin: 0,
        fontSize: '28px',
    },
};

export default App;
