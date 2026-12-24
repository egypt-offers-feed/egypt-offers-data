// Inline SVG icons (stroke style, 24x24). Built with DOM calls only.
const P = {
  share: 'M8 10H6a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-8a1 1 0 0 0-1-1h-2M12 15V3.5M8.5 7 12 3.5 15.5 7',
  dots: 'M12 4.6a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8ZM12 10.6a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8ZM12 16.6a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8Z',
  compass: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM15.5 8.5 13.2 13.2 8.5 15.5 10.8 10.8 15.5 8.5Z',
  phone: 'M8 3h8a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2ZM10.5 18h3',
  chevD: 'M6 9l6 6 6-6',
  ticket: 'M4 7h16v3a2 2 0 0 0 0 4v3H4v-3a2 2 0 0 0 0-4V7ZM14 7v2m0 3v1m0 3v2',
  check: 'M5 12.5l4.5 4.5L19 7.5',
  chevL: 'M15 5l-7 7 7 7',
  chevR: 'M9 5l7 7-7 7',
  tag: 'M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8ZM7.5 7.5h.01',
  sparkle: 'M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3ZM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8L19 16Z',
  book: 'M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5Zm2 14h13M8 7h7',
  scale: 'M12 3v18M5 21h14M5 7l-3 8a3 3 0 0 0 6 0L5 7Zm14 0-3 8a3 3 0 0 0 6 0l-3-8ZM5 7h14',
  shirt: 'M8 3 3 6l2 4 2-1v12h10V9l2 1 2-4-5-3a4 4 0 0 1-8 0Z',
  cart: 'M3 4h2l2.4 11.2a1 1 0 0 0 1 .8h8.8a1 1 0 0 0 1-.8L20 8H6.2M9 20.5h.01M17 20.5h.01',
  cartAdd: 'M3 4h2l2.4 11.2a1 1 0 0 0 1 .8h8.8a1 1 0 0 0 1-.8L20 8H6.2M12.5 9v5M10 11.5h5M9 20.5h.01M17 20.5h.01',
  search: 'M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14Zm9 16-4-4',
  filter: 'M3 5h18l-7 8v6l-4 2v-8L3 5Z',
  menu: 'M4 6h16M4 12h16M4 18h16',
  link: 'M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5',
  compare: 'M7 4v16M17 4v16M3 8l4-4 4 4M13 16l4 4 4-4',
  back: 'M15 5l-7 7 7 7',
  close: 'M5 5l14 14M19 5 5 19',
  pin: 'M12 21s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Zm0-9.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z',
  globe: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM3 12h18M12 3c2.5 2.5 3.5 5.7 3.5 9S14.500 18.500 12 21M12 3C9.500 5.500 8.500 8.700 8.500 12S9.500 18.500 12 21',
  moon: 'M20 14.5A8 8 0 0 1 9.500 4 8 8 0 1 0 20 14.500Z',
  refresh: 'M20 11a8 8 0 1 0-2.3 5.700M20 4v7h-7',
  bell: 'M6 9a6 6 0 1 1 12 0c0 6 2.5 7.5 2.5 7.5h-17S6 15 6 9ZM10 20a2 2 0 0 0 4 0',
  download: 'M12 4v11m0 0-4-4m4 4 4-4M5 20h14',
  user: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm-8 9a8 8 0 0 1 16 0',
  logout: 'M9 4H5a1 1 0 0 0-1 1v14a1 1 0 0 0 1 1h4M16 8l4 4-4 4M20 12H9',
  heart: 'M12 20.4C9.5 18.7 3.5 14.4 3.5 9.6A4.6 4.6 0 0 1 12 6.6a4.6 4.6 0 0 1 8.5 3c0 4.8-6 9.1-8.5 10.8Z',
  plus: 'M12 5v14M5 12h14', minus: 'M5 12h14', trash: 'M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13',
  image: 'M4 5h16v14H4V5Zm0 11 4-4 4 4 3-3 5 5',
  flag: 'M6 21V4m0 0 10 2.5L16 11l-10 2.5',
};
export function icon(name, size = 22) {
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('viewBox', '0 0 24 24'); svg.setAttribute('width', size); svg.setAttribute('height', size);
  svg.setAttribute('fill', 'none'); svg.setAttribute('stroke', 'currentColor'); svg.setAttribute('stroke-width', '1.9');
  svg.setAttribute('stroke-linecap', 'round'); svg.setAttribute('stroke-linejoin', 'round'); svg.setAttribute('aria-hidden', 'true');
  svg.setAttribute('focusable', 'false'); svg.classList.add('ico');
  const path = document.createElementNS(NS, 'path'); path.setAttribute('d', P[name] || P.tag); svg.appendChild(path);
  return svg;
}
