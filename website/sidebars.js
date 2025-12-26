// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  textbookSidebar: [
    {
      type: 'category',
      label: 'Introduction',
      items: ['introduction'],
    },
    {
      type: 'category',
      label: 'Chapters',
      items: [
        'chapters/ros2',
        'chapters/digital-twin',
        'chapters/ai-robot-brain',
        'chapters/vla'
      ],
    },
    {
      type: 'category',
      label: 'Features',
      items: [
        'features/ask-ai',
        'features/personalization',
        'features/translation'
      ],
    }
  ],
};

module.exports = sidebars;