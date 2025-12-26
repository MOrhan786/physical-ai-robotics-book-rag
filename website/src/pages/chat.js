import React, { useState, useEffect } from 'react';
import Layout from '@theme/Layout';
import clsx from 'clsx';
import styles from './chat.module.css';

export default function Chat() {
  const [messages, setMessages] = useState([
    { id: 1, type: 'ai', content: 'Hello! I\'m your AI assistant for the Physical AI & Humanoid Robotics textbook. Ask me any questions about the content!' }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Add user message
    const userMessage = { id: Date.now(), type: 'user', content: inputValue };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);
    setError('');

    try {
      // Call the backend API
      const response = await fetch('http://localhost:8000/chat/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question: inputValue })
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const result = await response.json();
      const aiResponse = {
        id: Date.now() + 1,
        type: 'ai',
        content: result.answer
      };
      setMessages(prev => [...prev, aiResponse]);
    } catch (err) {
      console.error('Chat error:', err);
      setError('Failed to get response. Make sure the backend server is running on port 8000.');
      const aiResponse = {
        id: Date.now() + 1,
        type: 'ai',
        content: `I'm sorry, I couldn't process your question. Please make sure the backend server is running. Error: ${err.message}`
      };
      setMessages(prev => [...prev, aiResponse]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Layout title="Ask AI" description="Ask questions about the textbook content">
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h1>Ask AI Questions</h1>
            <p>Ask questions about any topic in the textbook and get AI-powered answers.</p>

            {error && (
              <div className="alert alert--danger margin-bottom--md">
                <p>{error}</p>
                <p><small>Hint: Make sure the backend server is running on http://localhost:8000</small></p>
              </div>
            )}

            <div className={clsx('card', styles.chatContainer)}>
              <div className={styles.chatMessages}>
                {messages.map((message) => (
                  <div key={message.id} className={clsx(styles.message, styles[message.type])}>
                    <div className={styles.messageContent}>
                      {message.content}
                    </div>
                    <div className={styles.messageType}>
                      {message.type === 'user' ? 'You' : 'AI Assistant'}
                    </div>
                  </div>
                ))}
                {isLoading && (
                  <div className={clsx(styles.message, styles.ai)}>
                    <div className={styles.messageContent}>
                      <div className={styles.typingIndicator}>
                        <span></span>
                        <span></span>
                        <span></span>
                      </div>
                    </div>
                  </div>
                )}
              </div>

              <form onSubmit={handleSubmit} className={styles.chatInputForm}>
                <input
                  type="text"
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  placeholder="Ask a question about the textbook content..."
                  className={styles.chatInput}
                  disabled={isLoading}
                />
                <button type="submit" className={styles.chatButton} disabled={isLoading}>
                  Send
                </button>
              </form>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
}