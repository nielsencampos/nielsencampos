// The few words only the site writes, per language of content/. The rest is already in the language of each
// content/<lang>/: the resume, and labels.json with the words of the build (src/cv/labels.py: section titles,
// "expired"...). A language with no entry here gets the English words.

const WORDS = {
  en: {
    sizes: { short: 'Short', medium: 'Medium', extended: 'Extended' },
    otherSizes: 'Other sizes',
    size: 'Size',
    download: 'Download PDF',
    read: 'Read the resume',
    topicsIntro: 'The topics of this resume, grouped. Each one links to a short explanation of the subject.',
    learnMore: 'Learn more',
    trademarks: 'Product names and logos are trademarks of their owners, shown only to identify each product; no endorsement is implied.',
    tiers: { primary: 'primary', secondary: 'secondary' },
    version: 'Version',
  },
  'pt-BR': {
    sizes: { short: 'Curto', medium: 'Médio', extended: 'Completo' },
    otherSizes: 'Outros tamanhos',
    size: 'Tamanho',
    download: 'Baixar PDF',
    read: 'Ler o currículo',
    topicsIntro: 'Os tópicos deste currículo, agrupados. Cada um leva a uma explicação curta do assunto.',
    learnMore: 'Saiba mais',
    trademarks: 'Nomes e logotipos de produtos são marcas dos seus donos, mostrados só para identificar cada produto, sem sugerir qualquer endosso.',
    tiers: { primary: 'principal', secondary: 'secundário' },
    version: 'Versão',
  },
  'es-419': {
    sizes: { short: 'Corto', medium: 'Medio', extended: 'Completo' },
    otherSizes: 'Otros tamaños',
    size: 'Tamaño',
    download: 'Descargar PDF',
    read: 'Leer el currículum',
    topicsIntro: 'Los temas de este currículum, agrupados. Cada uno lleva a una explicación breve del tema.',
    learnMore: 'Más información',
    trademarks: 'Los nombres y logotipos de productos son marcas de sus dueños y se muestran solo para identificar cada producto, sin sugerir ningún respaldo.',
    tiers: { primary: 'principal', secondary: 'secundario' },
    version: 'Versión',
  },
};

export const words = (lang) => WORDS[lang] ?? WORDS.en;
