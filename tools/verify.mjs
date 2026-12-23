// Check syntax and named exports without executing animation code or starting a browser.
import vm from 'node:vm'
import path from 'node:path'
import fs from 'node:fs'
import assert from 'node:assert/strict'
const root = path.resolve('demo')
const modules = new Map()
function load(p) {
  const abs = path.resolve(p)
  assert.ok(abs.startsWith(root+path.sep))
  if (!modules.has(abs))
    modules.set(abs,new vm.SourceTextModule(fs.readFileSync(abs,'utf8'),{identifier:abs}))
  return modules.get(abs)
}
function resolve(specifier, ref) {
  if (specifier.startsWith('/')) return load(path.join(root,specifier))
  return load(path.resolve(path.dirname(ref.identifier),specifier))
}
for (const folder of ['demo','demo/detail','demo/core']) {
  for (const name of fs.readdirSync(folder).filter(n=>n.endsWith('.js'))) {
    const m = load(path.join(folder,name))
    if (m.status==='unlinked') await m.link(resolve)
  }
}
for (const script of fs.readdirSync('checks').filter(n=>n.endsWith('.mjs')))
  new vm.SourceTextModule(fs.readFileSync(path.join('checks',script),'utf8'))
const html = fs.readFileSync('demo/preview.html','utf8')
new vm.SourceTextModule(html.split('<script type="module">')[1].split('</script>')[0])
const {checkShots} = await import('data:text/javascript;base64,'+fs.readFileSync('demo/shots.js').toString('base64'))
assert.deepEqual(checkShots([['a',0,2],['b',2,4]],4),[])
assert.deepEqual(checkShots([['a',0,2],['b',1.5,3]],4).map(x=>x.gap),[-.5,1])
assert.throws(()=>checkShots([['bad',1,1]],1),RangeError)
console.log('Linked '+modules.size+' modules. Shot checks passed.')
