# Hand-drawn Unit 1 reading icons, v1.0.0. 40x40 viewBox, stroke = currentColor.
S = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
 "ch1-reg": f'''<g {S}><circle cx="20" cy="7" r="3.6"/><path d="M20 11v13M20 24l-4 11M20 24l4 11"/>
   <path d="M20 13.5c-3 .5-5 2-6 6l-1 5M20 13.5c3 .5 5 2 6 6l1 5"/>
   <path d="M11.6 24.6l1.4-.2.8 1.8M28.4 24.6l-1.4-.2-.8 1.8"/></g>''',
 "ch1-dir": f'''<g {S}><path d="M20 4v32" stroke-dasharray="2 3"/><path d="M12 12V5M9 8l3-3 3 3M12 28v7M9 32l3 3 3-3"/>
   <path d="M25 20h10M32 17l3 3-3 3M25 20" /><circle cx="20" cy="20" r="2.2" fill="currentColor"/></g>''',
 "ch1-pl": f'''<g {S}><circle cx="20" cy="8" r="3.4"/><path d="M14 14h12l-1 11h-10zM16 25l-1 10M24 25l1 10"/>
   <path d="M20 2v36" stroke-dasharray="3 2.5"/><path d="M6 20h28" stroke-dasharray="3 2.5"/></g>''',
 "ch1-cav": f'''<g {S}><path d="M17 4c-6 0-9 4-9 8 0 3 1 4 2 5l-1 3h4v4c0 3 1 5 3 6l1 6h12l1-8c1-4 0-7-2-9V13c0-6-4-9-11-9z"/>
   <ellipse cx="18" cy="10" rx="5" ry="3.5"/><path d="M29 15v14" stroke-width="2.6"/>
   <path d="M17 18h7M17 24h8" stroke-dasharray="1.5 2"/></g>''',
 "ch1-abd": f'''<g {S}><path d="M11 5c0 6-2 10-2 16s3 12 11 14c8-2 11-8 11-14s-2-10-2-16"/>
   <path d="M15.5 9v22M24.5 9v22M10 15h20M10 24h20"/><circle cx="20" cy="19.5" r="1" fill="currentColor"/></g>''',
 "ch1-ser": f'''<g {S}><path d="M13 13c3-5 13-5 15 1 2 5-1 12-8 13-6 1-10-8-7-14z" fill="currentColor" fill-opacity=".35"/>
   <path d="M10 11c4-8 19-8 21 2 3 9-3 17-11 18-9 1-14-11-10-20z"/>
   <path d="M6.5 9.5c5-10 25-10 28 3 4 12-4 22-15 23C7 37 1 21 6.5 9.5z" stroke-dasharray="3 2.4"/></g>''',
 "ch1-lvl": f'''<g {S}><path d="M4 35h10v-9h10v-9h12"/><circle cx="9" cy="29" r="2"/><circle cx="9" cy="29" r=".6" fill="currentColor"/>
   <ellipse cx="19" cy="20" rx="3.6" ry="2.8"/><circle cx="19" cy="20" r="1" fill="currentColor"/>
   <circle cx="30" cy="6.5" r="2.3"/><path d="M30 9v4M27 11.5h6"/></g>''',
 "ch1-home": f'''<g {S}><circle cx="20" cy="20" r="9"/><path d="M20 20l4-5"/><circle cx="20" cy="20" r="1.4" fill="currentColor"/>
   <path d="M7 14a14 14 0 0 1 22-7"/><path d="M29 3.5l.3 3.8-3.8.6"/>
   <path d="M33 26a14 14 0 0 1-22 7"/><path d="M11 36.5l-.3-3.8 3.8-.6"/></g>''',
}
