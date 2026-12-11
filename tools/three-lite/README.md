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
