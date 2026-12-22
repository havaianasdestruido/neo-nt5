// GitHub Pages serves project sites under /<repository>/, including the custom domain.
const fs = require('fs');
const path = require('path');
const repo = process.env.GITHUB_REPOSITORY || 'havaianasdestruido/neo-nt5';
const [organizationName, projectName] = repo.split('/');
const referenceSitemapItems = async ({defaultCreateSitemapItems, routes, siteConfig}) => {
  const guideItems = await defaultCreateSitemapItems({routes, siteConfig});
  const referenceDirectory = path.join(__dirname, 'static', 'reference');
  if (!fs.existsSync(referenceDirectory)) return guideItems;
  const referenceBaseUrl = `${siteConfig.url}${siteConfig.baseUrl}reference/`;
  const referenceItems = fs.readdirSync(referenceDirectory)
    .filter((filename) => filename.endsWith('.html'))
    .sort()
    .map((filename) => ({
      url: filename === 'index.html' ? referenceBaseUrl : `${referenceBaseUrl}${filename}`,
    }));
  return [...guideItems, ...referenceItems];
};
module.exports = {
  title: 'NEONT 5 documentation',
  tagline: 'Source, tests and build boundaries',
  url: 'https://pato.is-a.dev',
  baseUrl: `/${projectName}/`,
  trailingSlash: true,
  organizationName,
  projectName,
  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'throw',
  onBrokenAnchors: 'throw',
  presets: [['classic', {docs: {sidebarPath: require.resolve('./sidebars.js'), routeBasePath: '/'}, blog: false, sitemap: {createSitemapItems: referenceSitemapItems}, theme: {customCss: require.resolve('./src/css/custom.css')}}]],
  themeConfig: {navbar: {title: 'NEONT 5', items: [{to: '/', label: 'Guide', position: 'left'}, {href: `https://pato.is-a.dev/${projectName}/reference/`, label: 'Function index', position: 'left'}, {href: `https://github.com/${repo}`, label: 'GitHub', position: 'right'}]}, footer: {style: 'dark', copyright: 'NEONT 5 source documentation'}}
};
