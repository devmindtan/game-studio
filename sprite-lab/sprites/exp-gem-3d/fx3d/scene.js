// exp-gem-3d: Ngọc kinh nghiệm in 3D (candidate beside exp-gem, same 8x8 frame and anchor): a cut blue crystal turning,
// its facets flashing as they face the light. 8-frame "idle" loop.
export const config = { w: 8, h: 8, frames: 8, fps: 10, loop: true, pivot: [3.5, 3.5], alpha_cut: 120, colors: 5, anim: "idle", outline: "14111c" };

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0x80a8ff, 2.2));
  const sun = new THREE.DirectionalLight(0xffffff, 3.2);
  sun.position.set(-0.7, 0.8, 0.9);
  scene.add(sun);
  const gem = new THREE.Mesh(new THREE.OctahedronGeometry(3.3, 0),
    new THREE.MeshLambertMaterial({ color: 0x5ec0ff, flatShading: true }));
  gem.scale.set(0.95, 1.15, 0.95);
  gem.position.set(-0.5, 0.5, 0);
  scene.add(gem);
  const spark = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0xffffff }));
  spark.position.set(-1.5, 2, 5);
  scene.add(spark);
  return (t, i) => { gem.rotation.set(0.25, t * Math.PI / 2, 0); spark.visible = i % 4 === 1; };   // a glint every 4th frame   // octahedron: 4-fold, a quarter turn loops
}
