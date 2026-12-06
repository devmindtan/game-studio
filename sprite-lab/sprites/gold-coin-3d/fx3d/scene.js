// gold-coin-3d: Đồng vàng in 3D (candidate beside gold-coin, same 8x8 frame and anchor): a coin flipping on its
// vertical axis, rim and face lit. 8-frame "idle" loop.
export const config = { w: 8, h: 8, frames: 8, fps: 10, loop: true, pivot: [4, 4], alpha_cut: 120, colors: 5, anim: "idle", outline: "14111c" };

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0xc09040, 1.9));
  const sun = new THREE.DirectionalLight(0xffffff, 2.8);
  sun.position.set(-0.6, 0.7, 1);
  scene.add(sun);
  const coin = new THREE.Mesh(new THREE.CylinderGeometry(3.6, 3.6, 1.2, 12),
    new THREE.MeshLambertMaterial({ color: 0xf4c838, flatShading: true }));
  coin.rotation.x = Math.PI / 2;   // face the camera
  const holder = new THREE.Group(); holder.add(coin);
  const mark = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1.4), new THREE.MeshLambertMaterial({ color: 0xfff0a0 }));
  mark.position.set(-1, 1, 0); holder.add(mark);   // a shine on the face
  scene.add(holder);
  return (t) => { holder.rotation.y = t * Math.PI; };   // a half turn loops (the coin looks the same from behind)
}
