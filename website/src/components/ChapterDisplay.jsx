import React from 'react';
import clsx from 'clsx';
import styles from './ChapterDisplay.module.css';

const ChapterDisplay = ({ chapter, onNavigate }) => {
  return (
    <div className={styles.chapterContainer}>
      <header className={styles.chapterHeader}>
        <h1>{chapter.title}</h1>
        <div className={styles.chapterMeta}>
          <span className={styles.moduleTag}>{chapter.module}</span>
          <span className={styles.wordCount}>{chapter.word_count} words</span>
        </div>
      </header>

      <div className={styles.chapterContent}>
        <div className={styles.contentText}>
          {chapter.content}
        </div>

        <div className={styles.chapterNavigation}>
          <button
            className={styles.navButton}
            onClick={() => onNavigate('previous')}
          >
            Previous
          </button>
          <button
            className={styles.navButton}
            onClick={() => onNavigate('next')}
          >
            Next
          </button>
        </div>
      </div>
    </div>
  );
};

export default ChapterDisplay;