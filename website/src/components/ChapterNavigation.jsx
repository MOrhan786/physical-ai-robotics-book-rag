import React from 'react';
import clsx from 'clsx';
import styles from './ChapterNavigation.module.css';

const ChapterNavigation = ({ chapters, currentChapterId, onChapterSelect }) => {
  return (
    <nav className={styles.chapterNavigation}>
      <ul className={styles.chapterList}>
        {chapters.map((chapter) => (
          <li key={chapter.id} className={styles.chapterItem}>
            <button
              className={clsx(
                styles.chapterLink,
                currentChapterId === chapter.id && styles.activeChapter
              )}
              onClick={() => onChapterSelect(chapter.id)}
            >
              {chapter.title}
            </button>
          </li>
        ))}
      </ul>
    </nav>
  );
};

export default ChapterNavigation;