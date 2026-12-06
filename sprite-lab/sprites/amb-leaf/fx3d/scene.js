// amb-leaf: Rừng Âm U - one leaf tumbling in 3D (flat-shaded, the light flips across its face). It turns in place;
// the game moves it down and sideways (stages.json ambient.air drift), so the loop has no jump.
export const config = { w: 16, h: 16, frames: 16, fps: 10, loop: true, pivot: [8, 8], alpha_cut: 100, colors: 5 };

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0x8a7a60, 1.2));
  const sun = new THREE.DirectionalLight(0xffffff, 2.2);
  sun.position.set(-0.5, 1, 0.9);
  scene.add(sun);
  const shape = new THREE.Shape();
  shape.moveTo(0, -5); shape.quadraticCurveTo(4, -1, 0, 5); shape.quadraticCurveTo(-4, -1, 0, -5);
  const leaf = new THREE.Mesh(new THREE.ShapeGeometry(shape),
    new THREE.MeshLambertMaterial({ color: 0x8a6a34, side: THREE.DoubleSide, flatShading: true }));
  scene.add(leaf);
  return (t) => {
    const a = t * Math.PI * 2;
    leaf.rotation.set(Math.sin(a) * 0.9, Math.sin(a * 2 + 1) * 0.9, 0.6 + Math.sin(a) * 1.2);   // never edge-on: no empty frame
    leaf.position.set(Math.round(Math.sin(a) * 2), 0, 0);
  };
}
