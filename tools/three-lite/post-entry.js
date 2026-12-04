// Постобработка для /3d/ (только десктоп). Собирается отдельно и берёт ядро из глобального THREE (three.r160.lite.js),
// поэтому three.js не дублируется. Добавили новый проход — экспортируйте его здесь и пересоберите (npm run build).
export { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
export { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
export { GTAOPass } from 'three/examples/jsm/postprocessing/GTAOPass.js';
export { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
export { BokehPass } from 'three/examples/jsm/postprocessing/BokehPass.js';
export { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';
