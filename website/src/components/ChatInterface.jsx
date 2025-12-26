import React, { useState } from 'react';
import clsx from 'clsx';
import styles from './ChatInterface.module.css';

const ChatInterface = () => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Add user message
    const userMessage = { id: Date.now(), text: inputValue, sender: 'user' };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // In a real implementation, this would call the backend API
      // For now, we'll simulate an API call
      const response = await simulateApiCall(inputValue);

      const botMessage = {
        id: Date.now() + 1,
        text: response.answer,
        sender: 'bot',
        sources: response.sources
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      const errorMessage = {
        id: Date.now() + 1,
        text: 'Sorry, I encountered an error processing your question.',
        sender: 'bot',
        isError: true
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  // Simulate API call for demonstration
  const simulateApiCall = (question) => {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          answer: `This is a simulated response to your question: "${question}". In a real implementation, this would come from the RAG system based on the textbook content.`,
          sources: [
            { chapter_id: '1', section: 'introduction', text_snippet: 'This is a relevant text snippet...' }
          ]
        });
      }, 1000);
    });
  };

  return (
    <div className={styles.chatContainer}>
      <div className={styles.chatHeader}>
        <h3>Ask AI Assistant</h3>
        <p>Ask questions about the textbook content</p>
      </div>

      <div className={styles.chatMessages}>
        {messages.map((message) => (
          <div
            key={message.id}
            className={clsx(
              styles.message,
              message.sender === 'user' ? styles.userMessage : styles.botMessage
            )}
          >
            <div className={styles.messageText}>
              {message.text}
            </div>
            {message.sources && message.sources.length > 0 && (
              <div className={styles.sources}>
                <h4>Sources:</h4>
                <ul>
                  {message.sources.map((source, index) => (
                    <li key={index} className={styles.sourceItem}>
                      Chapter {source.chapter_id}, Section: {source.section}
                    </li>
                  ))}
                </ul>
              </div>
            )}
            {message.isError && (
              <div className={styles.error}>
                Please try rephrasing your question.
              </div>
            )}
          </div>
        ))}
        {isLoading && (
          <div className={clsx(styles.message, styles.botMessage)}>
            <div className={styles.typingIndicator}>
              <span></span>
              <span></span>
              <span></span>
            </div>
          </div>
        )}
      </div>

      <form onSubmit={handleSubmit} className={styles.chatForm}>
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Ask a question about the textbook..."
          className={styles.chatInput}
          disabled={isLoading}
        />
        <button
          type="submit"
          className={styles.chatButton}
          disabled={!inputValue.trim() || isLoading}
        >
          Send
        </button>
      </form>
    </div>
  );
};

export default ChatInterface;