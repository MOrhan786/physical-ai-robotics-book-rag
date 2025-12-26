import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function Chapters() {
  return (
    <Layout title="Textbook Chapters" description="Interactive AI-Native Textbook for Physical AI & Humanoid Robotics">
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--8 col--offset-2">
            <h1 className="hero__title">Textbook Chapters</h1>
            <p className="hero__subtitle">Explore the four comprehensive modules of Physical AI & Humanoid Robotics</p>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>1. The Robotic Nervous System (ROS 2)</h3>
                </div>
                <div className="card__body">
                  <p>Learn about Robot Operating System 2, the framework for building robot applications.</p>
                  <Link className="button button--primary" to="/docs/chapters/ros2">
                    Read Chapter
                  </Link>
                </div>
              </div>
            </div>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>2. The Digital Twin (Gazebo & Unity)</h3>
                </div>
                <div className="card__body">
                  <p>Explore simulation environments for robotics development.</p>
                  <Link className="button button--primary" to="/docs/chapters/digital-twin">
                    Read Chapter
                  </Link>
                </div>
              </div>
            </div>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>3. The AI-Robot Brain (NVIDIA Isaac™)</h3>
                </div>
                <div className="card__body">
                  <p>Understand AI-powered robotics with NVIDIA's platform.</p>
                  <Link className="button button--primary" to="/docs/chapters/ai-robot-brain">
                    Read Chapter
                  </Link>
                </div>
              </div>
            </div>

            <div className="margin-vert--lg">
              <div className="card">
                <div className="card__header">
                  <h3>4. Vision-Language-Action (VLA)</h3>
                </div>
                <div className="card__body">
                  <p>Discover multimodal AI systems that connect perception, language, and action.</p>
                  <Link className="button button--primary" to="/docs/chapters/vla">
                    Read Chapter
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
}