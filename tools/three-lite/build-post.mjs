// Сборка постобработки: аддоны three.js, но ядро берётся из уже загруженного window.THREE.
import { build } from 'esbuild';
import { fileURLToPath } from 'url';
const shim = fileURLToPath(new URL('./three-global.cjs', import.meta.url));
await build({
  entryPoints: ['post-entry.js'], bundle: true, minify: true, format: 'iife', globalName: 'THREE_POST', target: 'es2019', legalComments: 'none',
  banner: { js: '/* three.js r160 postprocessing (MIT, https://github.com/mrdoob/three.js) — для /3d/ (десктоп), ядро из глобального THREE, см. tools/three-lite */' },
  outfile: '../../3d/three.r160.post.js',
  plugins: [{ name: 'three-global', setup(b) { b.onResolve({ filter: /^three$/ }, () => ({ path: shim })); } }],
});
