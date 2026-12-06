// decor-wildflower: Đồng cỏ - a clump of three wild flowers swaying in the wind (seamless loop). Ground decor,
// does not block; muted petals so they never look like a gem or a pickup.
export const config = { w: 24, h: 24, frames: 12, fps: 6, loop: true, pivot: [12, 21], alpha_cut: 110, colors: 6 };

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0xffffff, 1.6));
  const sun = new THREE.DirectionalLight(0xffffff, 1.8);
  sun.position.set(-0.6, 1, 0.8);
  scene.add(sun);
  const stemMat = new THREE.MeshBasicMaterial({ color: 0x3f6136 });
  const petals = [0xb07ad0, 0xe0c050, 0xd07a8a];
  const stems = [];
  [[-5, 10], [0, 14], [5, 11]].forEach(([x, hgt], i) => {
    const g = new THREE.Group();
    g.position.set(x, -9, 0);
    const stem = new THREE.Mesh(new THREE.PlaneGeometry(1, hgt), stemMat);
    stem.position.y = hgt / 2;
    g.add(stem);
    const head = new THREE.Mesh(new THREE.OctahedronGeometry(3, 0),
      new THREE.MeshLambertMaterial({ color: petals[i], flatShading: true }));
    head.position.y = hgt;
    head.scale.set(1, 0.8, 1);
    g.add(head);
    const eye = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0xe8dca0 }));
    eye.position.set(0, hgt, 3);
    g.add(eye);
    g.userData = { ph: i * 0.9, head };
    scene.add(g);
    stems.push(g);
  });
  const leaf = new THREE.Mesh(new THREE.CircleGeometry(3, 6), new THREE.MeshBasicMaterial({ color: 0x33502f }));
  leaf.scale.set(1.6, 0.5, 1); leaf.position.set(0, -9, -1);
  scene.add(leaf);
  return (t) => {
    const a = t * Math.PI * 2;
    for (const g of stems) {
      g.rotation.z = Math.sin(a + g.userData.ph) * 0.14;
      g.userData.head.rotation.y = a;
    }
  };
}
