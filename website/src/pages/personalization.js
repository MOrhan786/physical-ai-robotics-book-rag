import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function Personalization() {
  return (
    <Layout title="Personalized Learning" description="Personalized learning experience for the AI textbook">
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h1>Personalized Learning Experience</h1>
            <p>The AI-Native Textbook adapts to your learning style and background to provide a personalized educational experience.</p>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>How Personalization Works</h3>
                </div>
                <div className="card__body">
                  <ol>
                    <li><strong>Profile Setup</strong>: Share your background and preferences during registration</li>
                    <li><strong>Content Adaptation</strong>: The system customizes content based on your profile</li>
                    <li><strong>Learning Path</strong>: Recommended chapters and topics based on your progress</li>
                    <li><strong>Reading Estimates</strong>: Personalized reading time estimates based on your pace</li>
                  </ol>
                </div>
              </div>
            </div>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>Personalization Features</h3>
                </div>
                <div className="card__body">
                  <h4>Content Customization</h4>
                  <ul>
                    <li><strong>Beginner Mode</strong>: Extra explanations and examples for beginners</li>
                    <li><strong>Advanced Mode</strong>: More technical details and advanced concepts</li>
                    <li><strong>Visual Learning</strong>: Emphasis on diagrams and visual aids</li>
                    <li><strong>Text-Based</strong>: More detailed text explanations</li>
                  </ul>

                  <h4>Learning Recommendations</h4>
                  <ul>
                    <li><strong>Adaptive Path</strong>: Recommended next chapters based on your progress</li>
                    <li><strong>Interest Matching</strong>: Content matching your stated interests</li>
                    <li><strong>Skill Level</strong>: Adjustments based on your experience level</li>
                  </ul>

                  <h4>Progress Tracking</h4>
                  <ul>
                    <li><strong>Chapter Completion</strong>: Track your progress through each chapter</li>
                    <li><strong>Learning Analytics</strong>: Insights into your learning patterns</li>
                    <li><strong>Achievement Badges</strong>: Recognition for completing milestones</li>
                  </ul>
                </div>
              </div>
            </div>

            <div className="margin-vert--lg text--center">
              <Link className="button button--primary button--lg" to="/auth">
                Set Up Your Profile
              </Link>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
}