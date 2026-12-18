import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { CONTENT, SIZES } from './settings.mjs';

// The few words only the site writes, per language of content/. The rest is already in the language of each
// content/<lang>/: the resume, and labels.json with the words of the build (src/cv/labels.py: section titles, the
// size names, "Download PDF", "Version", the group names...). A language with no entry here gets the English words.

const WORDS = {
  en: {
    otherSizes: 'Other sizes',
    size: 'Size',
    read: 'Read the resume',
    topicsIntro: 'The topics of this resume, grouped. Each one links to a short explanation of the subject.',
    learnMore: 'Learn more',
    trademarks: 'Product names and logos are trademarks of their owners, shown only to identify each product; no endorsement is implied.',
    tiers: { primary: 'primary', secondary: 'secondary' },
  },
  'pt-BR': {
    otherSizes: 'Outros tamanhos',
    size: 'Tamanho',
    read: 'Ler o currículo',
    topicsIntro: 'Os tópicos deste currículo, agrupados. Cada um leva a uma explicação curta do assunto.',
    learnMore: 'Saiba mais',
    trademarks: 'Nomes e logotipos de produtos são marcas dos seus donos, mostrados só para identificar cada produto, sem sugerir qualquer endosso.',
    tiers: { primary: 'principal', secondary: 'secundário' },
  },
  'es-419': {
    otherSizes: 'Otros tamaños',
    size: 'Tamaño',
    read: 'Leer el currículum',
    topicsIntro: 'Los temas de este currículum, agrupados. Cada uno lleva a una explicación breve del tema.',
    learnMore: 'Más información',
    trademarks: 'Los nombres y logotipos de productos son marcas de sus dueños y se muestran solo para identificar cada producto, sin sugerir ningún respaldo.',
    tiers: { primary: 'principal', secondary: 'secundario' },
  },
};

export const words = (lang) => WORDS[lang] ?? WORDS.en;

/** The words the build writes for the site: content/<lang>/labels.json (src/cv/labels.py, the group names). */
export const labels = (lang) => JSON.parse(readFileSync(join(CONTENT, lang, 'labels.json'), 'utf8'));

/** The words of a page: the site's own and, from labels.json, those the build already has. */
export const siteWords = (lang, label = labels(lang)) => ({
  ...words(lang),
  sizes: Object.fromEntries(SIZES.map((size, index) => [size, label.size_names[index]])),
  download: label.download,
  version: label.version,
});
