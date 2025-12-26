// @ts-check
// `@ts-check` enables type checking for this file.

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'AI-Native Textbook for Physical AI & Humanoid Robotics',
  tagline: 'Interactive, Intelligent Learning Experience',
  favicon: 'img/favicon.ico',

  // Set the production url of your site here
  url: 'https://your-docusaurus-site.example.com',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<organization-name>/<repo-name>/'
  baseUrl: '/',

  // GitHub pages deployment config.
  organizationName: 'facebook',
  projectName: 'docusaurus',

  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'warn',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: './sidebars.js',
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      // Replace with your project's social card
      image: 'img/docusaurus-social-card.jpg',
      navbar: {
        title: 'AI Textbook',
        logo: {
          alt: 'AI Textbook Logo',
          src: 'img/logo.svg',
        },
        items: [
          { to: '/chapters', label: 'Chapters', position: 'left' },
          { to: '/chat', label: 'Ask AI', position: 'left' },
          { to: '/auth', label: 'Login', position: 'right' },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Chapters',
            items: [
              {
                label: 'Chapter 1: ROS 2',
                to: '/docs/chapters/ros2',
              },
              {
                label: 'Chapter 2: Digital Twin',
                to: '/docs/chapters/digital-twin',
              },
              {
                label: 'Chapter 3: AI-Robot Brain',
                to: '/docs/chapters/ai-robot-brain',
              },
              {
                label: 'Chapter 4: VLA',
                to: '/docs/chapters/vla',
              },
            ],
          },
          {
            title: 'Features',
            items: [
              {
                label: 'Ask AI Questions',
                to: '/chat',
              },
              {
                label: 'Personalized Learning',
                to: '/personalization',
              },
              {
                label: 'Urdu Translation',
                to: '/translation',
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} AI-Native Textbook. Built with Docusaurus.`,
      },
      prism: {
        theme: require('prism-react-renderer').themes.github,
        darkTheme: require('prism-react-renderer').themes.dracula,
      },
    }),
};

module.exports = config;