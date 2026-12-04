# three-lite

`/3d/` использует урезанную сборку three.js r160 (`3d/three.r160.lite.js`) вместо полного `three.min.js`:
в неё попадают только классы, перечисленные в `entry.js`. Глобальный объект `THREE` сохраняется, поэтому код страницы не меняется.

Пересборка (нужен Node 18+):

```sh
cd tools/three-lite
npm install
npm run build
```

Если в `3d/index.html` появился новый `THREE.Something`, добавьте его в `entry.js` и пересоберите.
Проверить, что ничего не забыто:

```sh
grep -o "THREE\.[A-Za-z0-9_]*" 3d/index.html | sort -u
```

При смене версии three переименуйте файл (например, `three.r170.lite.js`) — он кешируется как immutable.

## Постобработка (`3d/three.r160.post.js`)

На десктопе страница дополнительно подгружает `three.r160.post.js`: EffectComposer, GTAO (мягкое затенение), UnrealBloom,
Bokeh (глубина резкости в режиме фокуса на раме) и OutputPass. Файл собирается из `post-entry.js` скриптом `build-post.mjs`
и берёт ядро three.js из глобального `THREE`, поэтому всё, что импортируют эти проходы из `three`, должно быть в `entry.js`.
`npm run build` собирает оба файла.

Список классов, нужных проходам, можно получить так: собрать `post-entry.js` с `three` как external и выписать все
`import { … } from 'three'` из входных файлов (metafile esbuild).

**Важно про кэш:** оба файла отдаются с `Cache-Control: immutable` (см. `netlify.toml`). После любой пересборки
увеличьте `?v=` у `three.r160.lite.js` (в `<link rel=preload>` и `<script id="three">`) и у `three.r160.post.js`
(`loadJS(...)`) в `3d/index.html`, иначе вернувшиеся посетители получат старую сборку без новых классов.
