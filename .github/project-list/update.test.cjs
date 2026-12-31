const {test} = require('node:test');
const assert = require('node:assert/strict');
const {update} = require('./update.cjs');
const groups = require('./captions.json');
const before = '# Amiga 3D Prints\n\nSafety notice\n\n<!-- PRINT-PROJECTS:START -->';
const after = '<!-- PRINT-PROJECTS:END -->\n\nTerms, credits and related projects\n';
const source = before + '\nold\n' + after;
const file = (path,md='') => ({path,md,size:1000});
const count = text => (text.match(/^\| \[/gm) || []).length;

test('new project without a caption, with a local image, followed by rename and deletion', () => {
  const files = [file('usb/README.md','# USB clamp\n\nHolds a **USB-A** socket.\n\n![clamp](images/Part%20A.jpg)'),
    file('usb/images/Part A.jpg'),file('usb/lid.STL'),file('usb/base.stl')];
  const first = update(source,files);
  assert.equal(count(first),1);
  assert.ok(first.includes('[USB clamp](usb/) | Holds a USB-A socket. | STL |'));
  assert.ok(first.includes('src="usb/images/Part%20A.jpg"'));
  assert.ok(first.startsWith(before) && first.endsWith(after));
  assert.equal(update(first,files),first);
  const renamed = update(first,files.map(f=>({...f,path:'new-'+f.path})));
  assert.ok(renamed.includes('[USB clamp](new-usb/)'));
  assert.equal(count(renamed),1);
  assert.equal(update(renamed,files.slice(0,2)),update(source,[]));
});

test('nested projects own all their sizes and sources, without phantom parent or revision rows', () => {
  const folder = 'zorro-lan-ide-cp/ethernet-bezel-spacers/';
  const files = ['README.md','stl/12mm.STL','stl/14mm.stl','source/parts.scad'].map(p=>file(folder+p));
  const result = update(source,files);
  assert.equal(count(result),1);
  assert.ok(result.includes('### Zorro LAN IDE CP'));
  assert.ok(result.includes('[Ethernet bezel spacers](' + folder + ')'));
  assert.ok(result.includes('| STL, OpenSCAD |'));
  const sibling = update(result,[...files,file('zorro-lan-ide-cp/clip/README.md','# Clip'),file('zorro-lan-ide-cp/clip/part.stl')]);
  assert.equal(count(sibling),2);
});

test('no README or image required, direct CAD files deduplicate extensions, unrelated files stay out', () => {
  const files = ['a4000-bay/model.step','a4000-bay/rev2.stp','a4000-bay/part.3mf','a4000-bay/part-Bambu.3mf',
    'docs/demo.stl','.github/test.stl','static/readme.md','images/sample.STL','spare.png','root.stl'].map(p=>file(p));
  const result = update(source,files);
  assert.equal(count(result),1);
  assert.ok(result.includes('### Amiga 4000 and 4000D'));
  assert.ok(result.includes('| 3MF, Bambu Studio 3MF, STEP |'));
  assert.doesNotMatch(result,/<img|undefined/);
});

test('local previews stay with their project and take priority over incidental illustrations', () => {
  const files = [file('mount/README.md','# Mount\n\n![badge](https://example.org/badge.png)\n\n![bolt](bolt.png)'),
    file('mount/bolt.png'),file('mount/Preview.jpg'),file('mount/x.scad'),file('tray/y.obj')];
  const result = update(source,files);
  assert.equal(count(result),2);
  assert.equal(result.match(/<img /g).length,1);
  assert.ok(result.includes('src="mount/Preview.jpg"'));
  assert.doesNotMatch(result,/example.org|bolt.png/);
});

test('plain text and encoded folder links keep the first two website columns intact', () => {
  const folder = 'A2000 Focus G/Clip #2 (left)';
  const files = [file(folder+'/README.md','# Clip | left\n\nFits the [drive](drive.md) | <i>lower</i> bay.'),
    file(folder+'/clip.stl')];
  const text = update(source,files);
  assert.ok(text.includes('### Amiga 2000 EATX'));
  assert.ok(text.includes('[Clip · left](A2000%20Focus%20G/Clip%20%232%20%28left%29/) | Fits the drive · lower bay.'));
  assert.equal(text.split('\n').find(l=>l.startsWith('| [')).split('|').length,6);
});

test('only valid marked regions change and captions are unique', () => {
  const all = groups.flatMap(g=>Object.keys(g.projects));
  assert.equal(new Set(all).size,all.length);
  for (const value of ['',source+source,after+before]) assert.throws(()=>update(value,[]),/single marked/);
  const crlf = source.replaceAll('\n','\r\n');
  assert.doesNotMatch(update(crlf,[file('a/x.stl')]),/(?<!\r)\n/);
});

test('A1200 Tower prints have a separate section from A2000 Focus G parts and A1200 wedge parts', () => {
  const files = ['a1200-tower-usb-hub-mount/mount.3mf','a1200-wedge/foot.stl','a2000-focus-g/caddy.stl'].map(p=>file(p));
  const result = update(source,files);
  const tower = result.split('### Amiga 1200 Tower')[1].split('### ')[0];
  assert.ok(tower.includes('a1200-tower-usb-hub-mount/'));
  assert.doesNotMatch(tower,/a1200-wedge|a2000-focus-g/);
  assert.equal(count(result),3);
});
