import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import { locales, repositoryUrl, resume, site, base } from './settings.mjs';
import { siteWords } from './words.mjs';

// The name and the links come from the public content/ of the main language, like every page (prepare.mjs).
const main = Object.values(locales)[0];
const { identity } = resume(main.content, 'extended');

/** A label in every language of the site: Starlight wants them by its own `lang`. */
const translated = (pick) => ({
  label: pick(siteWords(main.content)),
  translations: Object.fromEntries(Object.values(locales).slice(1).map(({ lang, content }) => [lang, pick(siteWords(content))])),
});

// LinkedIn and GitHub get their icon in the header; the repository is always there.
const ICONS = { linkedin: 'linkedin', github: 'github' };
const social = Object.entries(identity.links)
  .filter(([key]) => ICONS[key])
  .map(([key, href]) => ({ icon: ICONS[key], label: key === 'github' ? 'GitHub' : 'LinkedIn', href }));
if (!social.some(({ href }) => href.startsWith(repositoryUrl))) social.push({ icon: 'seti:git', label: 'Repository', href: repositoryUrl });

export default defineConfig({
  site,
  base,
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: identity.name,
      // The logo of the project; prepare.mjs copies it to public/ for the favicon.
      logo: { src: '../assets/logo.svg', alt: '' },
      favicon: '/logo.svg',
      locales: Object.fromEntries(Object.entries(locales).map(([key, { label, lang }]) => [key, { label, lang }])),
      social,
      customCss: ['./src/site.css'],
      components: { Footer: './src/components/Footer.astro' },
      sidebar: [
        // The resume and the topics take the title of their page, in the language of content/.
        { slug: 'resume' },
        { slug: 'topics' },
        // How this resume is built, and how to make yours: docs/template.md, in the language of the page.
        { slug: 'template' },
        {
          ...translated((w) => w.otherSizes),
          items: [
            { slug: 'resume/medium', ...translated((w) => w.sizes.medium) },
            { slug: 'resume/short', ...translated((w) => w.sizes.short) },
          ],
        },
      ],
    }),
  ],
});
