import React from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import styles from './index.module.css';

function HomepageHeader() {
  const { siteConfig } = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <h1 className="hero__title">{siteConfig.title}</h1>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/chapters">
            Start Learning
          </Link>
        </div>
      </div>
    </header>
  );
}

export default function Home() {
  const { siteConfig } = useDocusaurusContext();

  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="Interactive AI-Native Textbook for Physical AI & Humanoid Robotics">
      <HomepageHeader />
      <main>
        <section className={styles.features}>
          <div className="container">
            <div className="row">
              <div className="col col--4">
                <h2>Interactive Learning</h2>
                <p>Engage with AI-powered explanations and examples.</p>
              </div>
              <div className="col col--4">
                <h2>Personalized Content</h2>
                <p>Adapts to your background and learning pace.</p>
              </div>
              <div className="col col--4">
                <h2>AI-Powered Assistance</h2>
                <p>Ask questions and get answers grounded in the textbook.</p>
              </div>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}