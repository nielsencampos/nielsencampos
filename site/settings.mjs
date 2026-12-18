// What the site needs to know about where it lives and what it shows. No owner is written in the repository: GitHub
// Actions says it, and on a computer it comes from the remote, so a resume made from the template needs no change here.

import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

export const ROOT = join(import.meta.dirname, '..');

const remote = () => {
  try {
    return execFileSync('git', ['remote', 'get-url', 'origin'], { encoding: 'utf8', stdio: 'pipe' }).match(/([^/:]+\/[^/]+?)(\.git)?\s*$/)[1];
  } catch {
    return 'owner/repository';
  }
};

const [owner, repository] = (process.env.GITHUB_REPOSITORY ?? remote()).split('/');

export const repositoryUrl = `https://github.com/${owner}/${repository}`;
export const site = `https://${owner.toLowerCase()}.github.io`;
// A repository named <owner>.github.io is served at the root of that address; any other one under its own name.
export const base = repository.toLowerCase() === `${owner.toLowerCase()}.github.io` ? '' : `/${repository}`;

/** The public PDF of a size and language: an asset of the latest release (cv.build.public_pdf), never in git. */
export const pdfUrl = (size, lang) => `${repositoryUrl}/releases/latest/download/cv-${size}.${lang}.pdf`;

// The resume comes only from the public content/ that `cv build` writes, never from data.yml. CV_CONTENT points at
// another one, such as the one built from example_data.yml when the repository has none (a fresh clone, CI).
export const CONTENT = resolve(ROOT, process.env.CV_CONTENT ?? 'content');

// The shape of content/ this site reads: CONTENT_FORMAT in src/cv/build.py (a test keeps the two the same).
export const CONTENT_FORMAT = 4;

/** A file of content/, or a clear error when the build has not written it. */
const built = (path) => {
  if (!existsSync(path)) {
    throw new Error(
      `${path} not found: run \`uv run cv build\`, or \`npm run example\` to build the site from example_data.yml`,
    );
  }
  return JSON.parse(readFileSync(path, 'utf8'));
};

// The languages of cv.toml, in its order, as `cv build` writes them: the first one is the main language, at the root
// of the site.
const languages = built(join(CONTENT, 'languages.json'));

// Starlight has its own words in these languages; any other one is shown with its code as label.
const KNOWN = {
  en: { label: 'English', lang: 'en' },
  'pt-BR': { label: 'Português (Brasil)', lang: 'pt-BR' },
  // Plain `es` for Starlight: it has its own words in it, and none in es-419.
  'es-419': { label: 'Español (Latinoamérica)', lang: 'es' },
};

/** Starlight's locales, each with the language of its folder in content/ (`content`). */
export const locales = Object.fromEntries(
  languages.map((code, index) => [
    index ? code.toLowerCase() : 'root',
    { path: index ? code.toLowerCase() : '', content: code, ...(KNOWN[code] ?? { label: code, lang: code }) },
  ]),
);

/** One resume of content/: content/<lang>/<size>.json. */
export function resume(lang, size) {
  const path = join(CONTENT, lang, `${size}.json`);
  const data = built(path);
  if (data.format !== CONTENT_FORMAT) {
    throw new Error(`${path} has format ${data.format}, this site reads ${CONTENT_FORMAT}: build content/ again with \`uv run cv build\``);
  }
  return data;
}

export const SIZES = ['short', 'medium', 'extended'];
