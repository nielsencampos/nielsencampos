// Makes the pages of the site from the public content/ that `cv build` writes, so the site has no resume text of its
// own: the home page, the resume in each size, the topics and a page for each topic with its explanation, in every
// language. One more page, how the resume is
// built, comes from docs/template.md and its translations. Everything written here is ignored by git. It never reads
// data.yml.

import { copyFileSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { basename, dirname, extname, join, relative, resolve } from 'node:path';
import { CONTENT, ROOT, SIZES, base, locales, pdfUrl, repositoryUrl, resume } from './settings.mjs';
import { labels, siteWords } from './words.mjs';

const PAGES = join(import.meta.dirname, 'src/content/docs');
const PUBLIC = join(import.meta.dirname, 'public');
const GENERATED = join(import.meta.dirname, 'src/generated.json');
// The photo of a resume made from the example, when identity.photo is not in the repository.
const EXAMPLE_PHOTO = 'assets/example-photo.png';
// The logo of the project: the favicon and the header (astro.config.mjs) and the images of docs/template.md.
const LOGO = 'assets/logo.svg';
const TEMPLATE = 'docs/template.md';
const IMAGE = /\.(svg|png|jpe?g|gif|webp)$/i;

/** Text of content/ inside Markdown: every character that Markdown or HTML would read is escaped. */
const md = (text) =>
  String(text)
    .replace(/[\\`*_{}[\]<>#|~!&]/g, (char) => `\\${char}`)
    .replace(/^(\s*)([-+]|\d+[.)])(\s)/gm, (_, space, mark, after) => `${space}${mark.replace(/([-+.)])$/, '\\$1')}${after}`);

/** Text of content/ inside HTML. */
const html = (text) =>
  String(text).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');

/** A link of content/: only web and mail addresses, never javascript: and the like. */
const href = (url) => (/^(https?:|mailto:)/i.test(url) ? url.replaceAll(' ', '%20').replaceAll(')', '%29') : '#');

/** A group of skills or topics as the PDF and the README write it (cloud_infra → Cloud Infra, ai → AI): the build
 * writes the names into labels.json (cv.labels.Labels.group), so there is one rule. */
const groupName = (label, key) => label.groups?.[key] ?? key;

const LINK_NAMES = { linkedin: 'LinkedIn', github: 'GitHub', website: 'Website' };
const linkName = (key) => LINK_NAMES[key] ?? key;


const badge = (text, kind) => `<span class="cv-badge cv-badge-${kind}">${html(text)}</span>`;

const pageUrl = (locale, slug) => `${[base, locales[locale].path, slug].filter(Boolean).join('/')}/`;
const sizeSlug = (size) => (size === 'extended' ? 'resume' : `resume/${size}`);

function sizeLine(locale, size, w) {
  const lang = locales[locale].content;
  const links = SIZES.map((other) => (other === size ? `**${w.sizes[other]}**` : `[${w.sizes[other]}](${pageUrl(locale, sizeSlug(other))})`));

  return `${w.size}: ${links.join(' · ')} — [${w.download} (${w.sizes[size]})](${pdfUrl(size, lang)})`;
}

function resumePage(locale, size) {
  const lang = locales[locale].content;
  const cv = resume(lang, size);
  const label = labels(lang);
  const w = siteWords(lang, label);
  const out = [sizeLine(locale, size, w), ''];
  const section = (title, items, render) => {
    if (!items.length) return;
    out.push(`## ${md(title)}`, '');
    items.forEach((item) => out.push(...render(item)));
  };

  out.push(`## ${md(label.summary)}`, '', `${md(cv.identity.pitch)} ${md(cv.summary)}`, '');

  section(label.experience, cv.experience, (exp) => [
    `### ${md(exp.title)} · ${md(exp.company)}`,
    '',
    [md(exp.dates), md(exp.location), exp.client && `${md(label.client)}: ${md(exp.client)}`].filter(Boolean).join(' · '),
    '',
    ...exp.bullets.map((bullet) => `- ${md(bullet.text)}`),
    ...(exp.stack.length ? ['', `*${md(label.stack)}:* ${exp.stack.map(md).join(', ')}`] : []),
    '',
  ]);

  section(label.projects, cv.projects, (project) => [
    `### [${md(project.name)}](${href(project.url)})${project.version ? ` ${md(project.version)}` : ''}`,
    '',
    md(project.dates),
    '',
    ...project.bullets.map((bullet) => `- ${md(bullet.text)}`),
    ...(project.stack.length ? ['', `*${md(label.stack)}:* ${project.stack.map(md).join(', ')}`] : []),
    '',
  ]);

  section(label.education, cv.education, (degree) => [
    `- **${md(degree.degree)}** — ${degree.school_url ? `[${md(degree.school)}](${href(degree.school_url)})` : md(degree.school)}` +
      `${degree.school_short ? ` (${md(degree.school_short)})` : ''}` +
      `${degree.campus ? `, ${md(label.campus.replace('{name}', degree.campus))}` : ''} · ${md(degree.location)}`,
  ]);
  if (cv.education.length) out.push('');

  section(label.certifications, cv.certifications, (cert) => {
    // Expired: the date is the badge, "expired May 2025", as the PDF and the README write it.
    const until = cert.valid_through && (cert.expired
      ? ` · ${badge(`${label.expired} ${cert.valid_through}`, 'expired')}`
      : ` · ${md(label.valid_through)} ${md(cert.valid_through)}`);
    return [`- **${md(cert.name)}** — ${md(cert.issuer)} · ${md(cert.issued)}${until || ''}`];
  });
  if (cv.certifications.length) out.push('');

  section(label.languages, cv.languages, (language) => [`- **${md(language.name)}** — ${md(language.level)}`]);
  if (cv.languages.length) out.push('');

  section(label.skills, Object.entries(cv.skills), ([group, skills]) => [
    `- **${md(groupName(label, group))}:** ${skills.map((skill) => md(skill.name)).join(', ')}`,
  ]);
  if (Object.keys(cv.skills).length) out.push('');

  section(label.content, cv.content, (item) => [
    `### ${md(item.name)}`,
    '',
    `*${md(item.role)}* — ${md(item.description)}`,
    '',
    ...(item.stack.length ? [`*${md(label.stack)}:* ${item.stack.map(md).join(', ')}`, ''] : []),
    Object.entries(item.links).map(([key, url]) => `[${md(linkName(key))}](${href(url)})`).join(' · '),
    '',
  ]);

  section(label.interests, cv.interests.length ? [cv.interests] : [], (interests) => [interests.map((i) => md(i.name)).join(' · '), '']);

  return {
    title: size === 'extended' ? label.resume : `${label.resume} (${w.sizes[size]})`,
    description: cv.identity.headline,
    body: out.join('\n'),
  };
}

/** The explanation of a topic, content/<lang>/topics/<slug>.json (cv.topics), or null when it has none. */
function explanation(lang, slug) {
  const path = join(CONTENT, lang, 'topics', `${slug}.json`);

  return existsSync(path) ? JSON.parse(readFileSync(path, 'utf8')) : null;
}

/** The logo of a topic, copied from content/logos/ to public/logos/; decorative, since its name is next to it. */
function logo(file, size) {
  if (!file) return '';
  mkdirSync(join(PUBLIC, 'logos'), { recursive: true });
  copyFileSync(join(CONTENT, file), join(PUBLIC, file));

  return `<img class="cv-logo cv-logo-${size}" src="${base}/${file}" alt="" width="${size === 'large' ? 48 : 20}" height="${size === 'large' ? 48 : 20}">`;
}

function topicsPage(locale) {
  const lang = locales[locale].content;
  const cv = resume(lang, 'extended');
  const label = labels(lang);
  const w = siteWords(lang, label);
  const out = [w.topicsIntro, ''];

  for (const [group, topics] of Object.entries(cv.topics)) {
    out.push(`## ${md(groupName(label, group))}`, '');
    for (const topic of topics) {
      const found = explanation(lang, topic.slug);
      const marks = [topic.tier && badge(w.tiers[topic.tier], topic.tier)].filter(Boolean);
      const name = found ? `[${md(topic.topic)}](${pageUrl(locale, `topics/${topic.slug}`)})` : md(topic.topic);
      out.push(`- ${found?.logo ? `${logo(found.logo, 'small')} ` : ''}**${name}**${marks.length ? ` ${marks.join(' ')}` : ''}`);
    }
    out.push('');
  }
  out.push(`<p class="cv-trademarks">${html(w.trademarks)}</p>`, '');

  return { title: label.topics, description: cv.identity.headline, body: out.join('\n') };
}

/**
 * The page of one topic: its logo, tier and group, the explanation (general knowledge, written in topics/ of the
 * repository and copied by `cv build`) and where to learn more. The explanation is Markdown, as written.
 */
function topicPage(locale, group, topic, found) {
  const lang = locales[locale].content;
  const label = labels(lang);
  const w = siteWords(lang, label);
  const marks = [md(groupName(label, group)), topic.tier && badge(w.tiers[topic.tier], topic.tier)].filter(Boolean);
  const out = [`<div class="cv-topic">${logo(found.logo, 'large')}<p>${marks.join(' · ')}</p></div>`, '', found.body, ''];

  if (found.links.length) {
    out.push(`## ${md(w.learnMore)}`, '', ...found.links.map((link) => `- [${md(link.title)}](${href(link.url)})`), '');
  }
  out.push(`[← ${md(label.topics)}](${pageUrl(locale, 'topics')})`, '');
  if (found.logo) out.push(`<p class="cv-trademarks">${html(w.trademarks)}</p>`, '');

  return { title: topic.topic, description: found.body.split('\n')[0].replace(/[`*_]/g, '').slice(0, 160), body: out.join('\n') };
}

function homePage(locale, photo) {
  const lang = locales[locale].content;
  const cv = resume(lang, 'extended');
  const short = resume(lang, 'short');
  const w = siteWords(lang, labels(lang));
  const { identity } = cv;
  const links = Object.entries(identity.links).map(([key, url]) => ({ text: linkName(key), link: href(url), variant: 'minimal', icon: 'external' }));

  return {
    title: identity.name,
    description: identity.headline,
    template: 'splash',
    hero: {
      title: identity.name,
      tagline: identity.tagline,
      image: { html: `<img class="cv-photo" src="${photo}" alt="${html(identity.name)}">` },
      actions: [
        { text: w.download, link: pdfUrl('extended', lang), variant: 'primary', icon: 'download' },
        { text: w.read, link: pageUrl(locale, 'resume'), variant: 'secondary', icon: 'right-arrow' },
        ...links,
      ],
    },
    body: [
      `<p class="cv-headline">${html(identity.headline)}</p>`,
      `<p class="cv-location">${html(identity.location)}</p>`,
      '',
      md(identity.pitch),
      '',
      md(short.summary),
      '',
    ].join('\n'),
  };
}

/**
 * The guide to making a resume from this repository, docs/template.md in the language of the locale (English when
 * it has no translation). The page is the doc as GitHub shows it, less what the site already has: the title (the
 * page's own) and the line of languages (the site's menu). A link to another file of the repository goes to it on
 * GitHub, and an image is copied next to the site's pages.
 */
function templatePage(locale) {
  const lang = locales[locale].content;
  const translated = TEMPLATE.replace(/\.md$/, `.${lang}.md`);
  const file = existsSync(join(ROOT, translated)) ? translated : TEMPLATE;
  const lines = readFileSync(join(ROOT, file), 'utf8').split('\n');
  const title = lines.shift().replace(/^#\s+/, '');
  // The line of languages: each one a link, or in bold for the language of the doc, separated by ` · `.
  const language = /^(\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))( · (\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\)))+\s*$/;
  const body = lines.filter((line) => !language.test(line)).join('\n');
  const folder = dirname(join(ROOT, file));
  const target = (link) => {
    if (/^([a-z][a-z0-9+.-]*:|#|\/)/i.test(link)) return link;
    const [path, anchor] = link.split('#');
    const absolute = resolve(folder, path);
    if (IMAGE.test(path)) {
      copyFileSync(absolute, join(PUBLIC, basename(absolute)));
      return `${base}/${basename(absolute)}`;
    }
    return `${repositoryUrl}/blob/HEAD/${relative(ROOT, absolute)}${anchor ? `#${anchor}` : ''}`;
  };
  const description = body.split('\n\n').map((part) => part.trim()).find((part) => part && !/^[<#|`-]/.test(part)) ?? title;

  return {
    title,
    description: description.replace(/\s+/g, ' ').replace(/[`*[\]]|\([^)]*\)/g, ''),
    body: body
      .replace(/\]\(([^)\s]+)\)/g, (_, link) => `](${target(link)})`)
      .replace(/\b(src|href)="([^"]+)"/g, (_, attribute, link) => `${attribute}="${target(link)}"`),
  };
}


function write(locale, slug, { body, ...fields }) {
  const page = join(PAGES, locales[locale].path, `${slug || 'index'}.md`);

  mkdirSync(dirname(page), { recursive: true });
  writeFileSync(page, `---\n${JSON.stringify(fields)}\n---\n${body}`);
}

rmSync(PAGES, { recursive: true, force: true });
rmSync(PUBLIC, { recursive: true, force: true });
mkdirSync(PUBLIC, { recursive: true });

// The photo of identity.photo (relative to the root, where data.yml lives), or the example one.
const main = resume(locales.root.content, 'extended');
const photoSource = existsSync(join(ROOT, main.identity.photo)) ? main.identity.photo : EXAMPLE_PHOTO;
const photoFile = `photo${extname(photoSource)}`;
copyFileSync(join(ROOT, photoSource), join(PUBLIC, photoFile));
copyFileSync(join(ROOT, LOGO), join(PUBLIC, basename(LOGO)));

for (const locale of Object.keys(locales)) {
  write(locale, '', homePage(locale, `${base}/${photoFile}`));
  for (const size of SIZES) write(locale, sizeSlug(size), resumePage(locale, size));
  write(locale, 'topics', topicsPage(locale));
  const lang = locales[locale].content;
  for (const [group, topics] of Object.entries(resume(lang, 'extended').topics)) {
    for (const topic of topics) {
      const found = explanation(lang, topic.slug);
      if (found) write(locale, `topics/${topic.slug}`, topicPage(locale, group, topic, found));
    }
  }
  write(locale, 'template', templatePage(locale));
}

// What the layout needs: the name, the photo and the version tag of the build, for the footer.
writeFileSync(
  GENERATED,
  JSON.stringify(
    {
      name: main.identity.name,
      photo: photoFile,
      version: main.version ?? null,
      links: main.identity.links,
      footer: Object.fromEntries(Object.values(locales).map(({ lang, content }) => [lang, labels(content).version])),
    },
    null,
    2,
  ),
);

console.log(`${Object.keys(locales).length} languages from ${CONTENT}, version ${main.version}, for ${base || '/'}.`);
