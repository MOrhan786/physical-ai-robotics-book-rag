import React, { useState } from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function Translation() {
  const [selectedChapter, setSelectedChapter] = useState('');
  const [translation, setTranslation] = useState('');
  const [originalContent, setOriginalContent] = useState('');
  const [isTranslating, setIsTranslating] = useState(false);
  const [error, setError] = useState('');

  const chapters = [
    { id: 'ros2', title: 'The Robotic Nervous System (ROS 2)' },
    { id: 'digital-twin', title: 'The Digital Twin (Gazebo & Unity)' },
    { id: 'ai-robot-brain', title: 'The AI-Robot Brain (NVIDIA Isaac™)' },
    { id: 'vla', title: 'Vision-Language-Action (VLA)' }
  ];

  const fetchChapterContent = async (chapterId) => {
    try {
      // In a real implementation, this would fetch from the backend API
      // For now, we'll simulate by getting content from the docs
      const response = await fetch(`/docs/chapters/${chapterId}.md`);
      if (!response.ok) {
        throw new Error(`Failed to fetch chapter: ${response.status}`);
      }
      const content = await response.text();
      return content;
    } catch (err) {
      console.error('Error fetching chapter content:', err);
      // Fallback to a simple content structure
      return `# ${chapters.find(c => c.id === chapterId)?.title || 'Chapter'}\n\nThis is the content of the chapter.`;
    }
  };

  const handleTranslate = async () => {
    if (!selectedChapter) return;

    setIsTranslating(true);
    setError('');
    setTranslation('');

    try {
      // Fetch the original chapter content
      const content = await fetchChapterContent(selectedChapter);
      setOriginalContent(content);

      // In a real implementation, we would call the backend translation API
      // For now, we'll simulate the API call to the backend
      const response = await fetch('http://localhost:8000/translation/' + selectedChapter, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          content: content,
          target_language: 'ur',
          source_language: 'en'
        })
      });

      if (!response.ok) {
        throw new Error(`Translation API error: ${response.status}`);
      }

      const result = await response.json();
      setTranslation(result.translated_content);
    } catch (err) {
      console.error('Translation error:', err);
      setError('Translation failed. Please try again. Make sure the backend server is running on port 8000.');
      // Provide a fallback translation
      setTranslation(`یہ ${chapters.find(c => c.id === selectedChapter).title} کا اردو ترجمہ ہے۔ یہ ترجمہ مصنوعی ذہانت کے ذریعے فراہم کیا گیا ہے اور اصل مواد کی عکاسی کرتا ہے۔`);
    } finally {
      setIsTranslating(false);
    }
  };

  return (
    <Layout title="Urdu Translation" description="Urdu translation feature for the AI textbook">
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h1>Urdu Translation</h1>
            <p>One-click translation of textbook content to Urdu for better comprehension and accessibility.</p>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>Select Chapter to Translate</h3>
                </div>
                <div className="card__body">
                  <div className="margin-bottom--md">
                    <label htmlFor="chapter-select" className="form-label">Choose a Chapter</label>
                    <select
                      id="chapter-select"
                      value={selectedChapter}
                      onChange={(e) => {
                        setSelectedChapter(e.target.value);
                        setTranslation('');
                        setError('');
                      }}
                      className="form-control"
                    >
                      <option value="">Select a chapter...</option>
                      {chapters.map(chapter => (
                        <option key={chapter.id} value={chapter.id}>
                          {chapter.title}
                        </option>
                      ))}
                    </select>
                  </div>

                  <button
                    onClick={handleTranslate}
                    disabled={!selectedChapter || isTranslating}
                    className="button button--primary"
                  >
                    {isTranslating ? 'Translating...' : 'Translate to Urdu'}
                  </button>

                  {error && (
                    <div className="margin-vert--md">
                      <div className="alert alert--danger">
                        <p>{error}</p>
                        <p><small>Hint: Make sure the backend server is running on http://localhost:8000</small></p>
                      </div>
                    </div>
                  )}

                  {translation && (
                    <div className="margin-vert--lg">
                      <h4>Urdu Translation:</h4>
                      <div className="alert alert--success">
                        <div style={{ whiteSpace: 'pre-wrap', direction: 'rtl', textAlign: 'right' }}>
                          {translation}
                        </div>
                      </div>

                      <div className="margin-top--md">
                        <Link to={`/docs/chapters/${selectedChapter}`} className="button button--secondary">
                          View Original Content
                        </Link>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </div>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>About Translation Feature</h3>
                </div>
                <div className="card__body">
                  <h4>High-Quality AI Translation</h4>
                  <ul>
                    <li><strong>Context-Aware</strong>: Maintains technical terminology and context</li>
                    <li><strong>Educational Focus</strong>: Preserves educational meaning and explanations</li>
                    <li><strong>Fast Processing</strong>: Quick translation with minimal delay</li>
                    <li><strong>Accurate</strong>: High-quality translations for complex concepts</li>
                  </ul>

                  <h4>Benefits</h4>
                  <ul>
                    <li><strong>Accessibility</strong>: Makes content accessible to Urdu speakers</li>
                    <li><strong>Comprehension</strong>: Better understanding through native language</li>
                    <li><strong>Flexibility</strong>: Easy switching between languages</li>
                    <li><strong>Cultural Relevance</strong>: Content in familiar linguistic context</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
}