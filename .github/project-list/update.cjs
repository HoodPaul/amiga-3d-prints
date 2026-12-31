// Build the project list from the checked-out commit, with no network requests.
const fs = require('node:fs');
const {execFileSync} = require('node:child_process');
const groups = require('./captions.json');
const start = '<!-- PRINT-PROJECTS:START -->';
const end = '<!-- PRINT-PROJECTS:END -->';
const formats = {stl:'STL', '3mf':'3MF', bambu:'Bambu Studio 3MF', step:'STEP',
  stp:'STEP', scad:'OpenSCAD', obj:'OBJ', f3d:'Fusion', fcstd:'FreeCAD'};
const isReadme = path => /\/readme\.md$/i.test(path);
const encode = path => path.split('/').map(part => encodeURIComponent(part)
  .replace(/\(/g, '%28').replace(/\)/g, '%29')).join('/');

function trackedFiles() {
  const git = args => execFileSync('git', args, {encoding:'utf8',maxBuffer:32 * 1024 * 1024});
  const entries = git(['ls-tree','-rlz','HEAD']).split('\0').filter(Boolean);
  return entries.flatMap(entry => {
    const tab = entry.indexOf('\t');
    const [mode, type, sha, size] = entry.slice(0, tab).split(/\s+/);
    if (type !== 'blob' || mode === '120000' || !(Number(size) > 0)) return [];
    const path = entry.slice(tab + 1);
    const md = isReadme(path) && size <= 1000000 ? git(['cat-file','blob',sha]) : '';
    return [{path, size:Number(size), md}];
  });
}

// Match the builds website. The closest README owns nested models. Otherwise
// a top-level project can start with just an STL and no description or picture.
function projects(files) {
  const visible = files.filter(f => !f.path.split('/').some(p => !p || p.startsWith('.')) &&
    !/^(docs?|assets|images|photos)\//i.test(f.path));
  const roots = new Set(visible.filter(f => isReadme(f.path))
    .map(f => f.path.slice(0, f.path.lastIndexOf('/'))));
  const folders = new Map();
  for (const file of visible) {
    const parts = file.path.split('/');
    if (parts.length < 2) continue;
    parts.pop();
    while (parts.length > 1 && !roots.has(parts.join('/'))) parts.pop();
    const folder = parts.join('/');
    const path = file.path.slice(folder.length + 1);
    if (!folders.has(folder)) folders.set(folder, {types:new Set(), images:new Set(), md:''});
    const project = folders.get(folder);
    if (/^readme\.md$/i.test(path)) project.md = file.md || '';
    if (/\.(png|jpe?g|webp|gif)$/i.test(path) && file.size <= 8000000) project.images.add(path);
    const ext = path.match(/\.([^.\/]+)$/)?.[1].toLowerCase();
    if (ext === '3mf' && /[._ -]bambu(?:[._ -]studio)?\.3mf$/i.test(path)) project.types.add('bambu');
    else if (ext !== 'bambu' && Object.hasOwn(formats,ext)) project.types.add(ext);
  }
  for (const [key, project] of folders) if (!project.types.size) folders.delete(key);
  return folders;
}

function preview({images, md}) {
  const files = [...images];
  const cover = files.find(f => /^(?:docs\/)?profile\.(png|jpe?g|webp)$/i.test(f)) ||
    files.find(f => /(^|\/)(preview|cover|hero)\./i.test(f));
  if (cover) return cover;
  for (const match of md.matchAll(/!\[[^\]\n]*\]\((?:<([^>]+)>|([^)]+))\)|<img\b[^>]*?\bsrc=["']([^"']+)["']/gi)) {
    let path = (match[1] || match[2] || match[3]).trim().replace(/\s+["'].*["']$/, '').split(/[?#]/)[0];
    try { path = decodeURIComponent(path).replace(/^\.\//, ''); } catch { continue; }
    if (images.has(path) && !/badge|shield|logo|icon|avatar|banner/i.test(path)) return path;
  }
  return files.find(f => /[-_ ]preview\./i.test(f));
}

// These cells are also read by the website. Keep them plain, single-line text.
function clean(value, limit) {
  const text = value.replace(/!?\[([^\]]*)\]\([^)]+\)/g,'$1')
    .replace(/<[^>]*>/g,'').replace(/[\x60*\\<>]/g,'').replace(/\[/g,'(').replace(/\]/g,')')
    .replace(/\|/g,'·').replace(/\s+/g,' ').trim();
  return text.length <= limit ? text : text.slice(0,limit - 1).replace(/\s+\S*$/,'') + '…';
}

function details(folder, md) {
  const heading = md.match(/^#[ \t]+([^\r\n]+)/m)?.[1];
  const name = clean(heading || '', 90) || clean(folder.split('/').pop().replace(/[-_]+/g,' '),90) || 'Print project';
  const summary = md.split(/\r?\n\s*\r?\n/).filter(s => !/^\s*(?:[#>!<|\x60~-]|\*\s)/.test(s))
    .map(s => clean(s,180)).find(s => /^[\p{L}\d]/u.test(s) && !/https?:/i.test(s));
  return {name,description:summary || 'Open the project folder to see the available models.'};
}

function category(folder, name) {
  const text = (folder + ' ' + name).replace(/[-_/]+/g,' ');
  if (/\bzorro\s*lan\s*ide\s*cp\b/i.test(text)) return 'zorro';
  if (/\b(?:a(?:miga)?\s*)?1200\s*tower\b/i.test(text)) return 'a1200-tower';
  if (/\b(?:a(?:miga)?\s*)?4000d?\b/i.test(text)) return 'a4000';
  if (/\b2000\b|\ba2000\b/i.test(text) && /\bfocus\s*g\b/i.test(text)) return 'focus';
  return 'other';
}

function tables(files) {
  const folders = projects(files);
  const sections = [...groups, {id:'other',title:'Other Amiga parts',projects:{}}];
  const rows = new Map(sections.map(g => [g.id,[]]));
  function add(group, folder, caption) {
    const project = folders.get(folder);
    if (!project) return;
    const types = new Set(Object.keys(formats).filter(key => project.types.has(key)).map(key => formats[key]));
    const image = preview(project);
    const path = encode(folder) + '/';
    const src = image && path + encode(image);
    const alt = caption.name.replaceAll('&','&amp;').replaceAll('"','&quot;');
    const picture = src ? '<a href="' + src + '"><img src="' + src + '" width="160" alt="' + alt + '"></a>' : '';
    rows.get(group).push('| [' + caption.name + '](' + path + ') | ' + caption.description +
      ' | ' + [...types].join(', ') + ' | ' + picture + ' |');
    folders.delete(folder);
  }
  // Captions retain the original names, fit notes and order. They never add
  // rows on their own, so deleted folders disappear even if a caption remains.
  for (const group of sections) {
    for (const [folder, caption] of Object.entries(group.projects)) add(group.id,folder,caption);
  }
  for (const folder of [...folders.keys()].sort()) {
    const caption = details(folder, folders.get(folder).md);
    add(category(folder, caption.name), folder, caption);
  }
  return sections.filter(g => rows.get(g.id).length).map(g => [
    '### ' + g.title, '', '| Part | Fit and purpose | Files | Preview |',
    '| --- | --- | --- | :---: |', ...rows.get(g.id)
  ].join('\n')).join('\n\n');
}

function update(source, files) {
  if (source.split(start).length !== 2 || source.split(end).length !== 2 || source.indexOf(start) > source.indexOf(end)) {
    throw new Error('Expected a single marked project list in README.md');
  }
  const body = tables(files);
  const newline = source.includes('\r\n') ? '\r\n' : '\n';
  return source.slice(0, source.indexOf(start) + start.length) +
    ('\n\n' + body + '\n\n').replaceAll('\n',newline) + source.slice(source.indexOf(end));
}

module.exports = {update,trackedFiles};
if (require.main === module) {
  const original = fs.readFileSync('README.md','utf8');
  const result = update(original,trackedFiles());
  if (result !== original) fs.writeFileSync('README.md',result);
  console.log('Print projects: ' + (result.match(/^\| \[/gm) || []).length);
}
