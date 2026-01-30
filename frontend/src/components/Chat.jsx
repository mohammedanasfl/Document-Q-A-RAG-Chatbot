import React, { useState } from 'react';
import { askQuestion } from '../api';
import ReactMarkdown from 'react-markdown';

const Chat = () => {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);

    const handleSubmit = async (e) => {
        e.preventDefault();

        if (!input.trim()) {
            return;
        }

        const userMessage = { role: 'user', content: input };
        setMessages((prev) => [...prev, userMessage]);
        setInput('');
        setLoading(true);

        try {
            const result = await askQuestion(input);
            const botMessage = { role: 'bot', content: result.answer };
            setMessages((prev) => [...prev, botMessage]);
        } catch (error) {
            const errorMessage = { role: 'bot', content: 'Error getting answer. Please try again.' };
            setMessages((prev) => [...prev, errorMessage]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={styles.container}>
            <h2 style={styles.title}>Ask Questions</h2>

            <div style={styles.messageList}>
                {messages.length === 0 && (
                    <p style={styles.emptyState}>Upload documents and start asking questions!</p>
                )}

                {messages.map((msg, index) => (
                    <div
                        key={index}
                        style={msg.role === 'user' ? styles.userMessage : styles.botMessage}
                    >
                        <strong>{msg.role === 'user' ? 'You' : 'Bot'}:</strong>
                        {msg.role === 'user' ? (
                            msg.content
                        ) : (
                            <ReactMarkdown>{msg.content}</ReactMarkdown>
                        )}
                    </div>
                ))}

                {loading && <p style={styles.loading}>Thinking...</p>}
            </div>

            <form onSubmit={handleSubmit} style={styles.form}>
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Ask a question..."
                    disabled={loading}
                    style={styles.input}
                />
                <button type="submit" disabled={loading} style={styles.button}>
                    Send
                </button>
            </form>
        </div>
    );
};

const styles = {
    container: {
        padding: '20px',
        display: 'flex',
        flexDirection: 'column',
        height: 'calc(100vh - 200px)',
    },
    title: {
        margin: '0 0 15px 0',
        fontSize: '20px',
        color: '#333',
    },
    messageList: {
        flex: 1,
        overflowY: 'auto',
        marginBottom: '20px',
        border: '1px solid #ddd',
        borderRadius: '4px',
        padding: '15px',
        backgroundColor: '#fff',
    },
    emptyState: {
        color: '#999',
        textAlign: 'center',
    },
    userMessage: {
        marginBottom: '15px',
        padding: '10px',
        backgroundColor: '#e3f2fd',
        borderRadius: '4px',
    },
    botMessage: {
        marginBottom: '15px',
        padding: '10px',
        backgroundColor: '#f5f5f5',
        borderRadius: '4px',
    },
    loading: {
        color: '#666',
        fontStyle: 'italic',
    },
    form: {
        display: 'flex',
        gap: '10px',
    },
    input: {
        flex: 1,
        padding: '10px',
        fontSize: '14px',
        border: '1px solid #ccc',
        borderRadius: '4px',
    },
    button: {
        padding: '10px 20px',
        fontSize: '14px',
        backgroundColor: '#007bff',
        color: 'white',
        border: 'none',
        borderRadius: '4px',
        cursor: 'pointer',
    },
};

export default Chat;
