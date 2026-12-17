/* Run on the page to capture the layout and language for a shared baseline. */
(() => {
  const shellSelector = 'header,nav,aside,footer,[role="navigation"],[role="contentinfo"]';
  const selector = shellSelector + ',main,section,article,form,table,[role="main"],[role="region"],[role="dialog"],h1,h2,h3';
  const visible = node => node.getClientRects().length && getComputedStyle(node).visibility !== 'hidden';
  const label = node => (node.getAttribute('aria-label') || node.textContent.trim() || node.querySelector('img[alt]')?.alt || '').trim().replace(/\s+/g, ' ').slice(0, 40);
  const pick = (root, query, limit) => Array.from(root.querySelectorAll(query)).filter(visible).slice(0, limit).map(label).filter(Boolean);
  const rect = node => {
    const {left, top, width, height} = node.getBoundingClientRect();
    return [left, top, width, height].map(Math.round);
  };
  const root = document.querySelector('main,[role="main"]') || document.body;
  const textStyle = getComputedStyle(root);
  const localSections = Array.from(root.querySelectorAll(selector)).filter(visible);
  const shell = Array.from(document.querySelectorAll(shellSelector))
    .filter(node => visible(node) && !root.contains(node)).slice(0, 5);
  const sections = [...new Set([...shell, root, ...localSections])].slice(0, 22)
    .sort((a, b) => a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1);
  const media = Array.from(document.querySelectorAll('img,video,audio[controls]'))
    .filter(node => visible(node) && node.getBoundingClientRect().width >= 96)
    .slice(0, 6).map(node => ({tag: node.localName, name: (node.alt || label(node)).slice(0, 40), box: rect(node)}));
  const links = pick(root, 'a[href]', 8);
  return {
    lang: document.documentElement.lang,
    dir: textStyle.direction,
    viewport: [innerWidth, innerHeight],
    type: [textStyle.fontFamily, textStyle.fontSize, textStyle.lineHeight],
    colors: [textStyle.color, textStyle.backgroundColor, getComputedStyle(document.body).backgroundColor],
    regions: sections.map(node => ({
      tag: node.getAttribute('role') || node.localName,
      name: node.getAttribute('aria-label') || (/^H[1-3]$/.test(node.tagName) ? label(node) : pick(node, 'h1,h2,h3,legend', 1)[0] || ''),
      box: rect(node),
      ...(node.matches('nav,footer,[role="navigation"],[role="contentinfo"]') ? {links: pick(node, 'a,button', 6)} : {}),
      ...(node.matches('table') ? {columns: pick(node, 'thead th', 10), rowCount: node.querySelectorAll('tbody tr').length} : {})
    })),
    ...(media.length ? {media} : {}),
    ...(links.length ? {links: [...new Set(links)]} : {}),
    actions: [...new Set(pick(root, 'button,[role="button"],label,summary', 16))]
  };
})()
