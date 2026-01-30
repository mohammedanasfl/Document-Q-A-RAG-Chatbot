import React, { useState } from 'react';
import { uploadDocuments } from '../api';

const Upload = () => {
    const [uploading, setUploading] = useState(false);
    const [message, setMessage] = useState('');

    const handleFileUpload = async (e) => {
        const files = e.target.files;

        if (files.length === 0) {
            return;
        }

        setUploading(true);
        setMessage('');

        try {
            const result = await uploadDocuments(files);
            setMessage(result.message);
        } catch (error) {
            setMessage('Upload failed. Please try again.');
        } finally {
            setUploading(false);
            e.target.value = '';
        }
    };

    return (
        <div style={styles.container}>
            <h2 style={styles.title}>Upload Documents</h2>
            <input
                type="file"
                multiple
                accept=".pdf,.txt,.md"
                onChange={handleFileUpload}
                disabled={uploading}
                style={styles.input}
            />
            {uploading && <p style={styles.loading}>Uploading...</p>}
            {message && <p style={styles.message}>{message}</p>}
        </div>
    );
};

const styles = {
    container: {
        padding: '20px',
        borderBottom: '1px solid #ddd',
        backgroundColor: '#f9f9f9',
    },
    title: {
        margin: '0 0 15px 0',
        fontSize: '20px',
        color: '#333',
    },
    input: {
        padding: '10px',
        fontSize: '14px',
        border: '1px solid #ccc',
        borderRadius: '4px',
    },
    loading: {
        marginTop: '10px',
        color: '#666',
    },
    message: {
        marginTop: '10px',
        color: '#28a745',
    },
};

export default Upload;
