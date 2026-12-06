// decor-cattail: Đầm Lầy Độc - a clump of cattails (bulrush) swaying (seamless loop). Ground decor, does not block.
export const config = { w: 24, h: 32, frames: 12, fps: 6, loop: true, pivot: [12, 29], alpha_cut: 110, colors: 6 };

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0x7a7a60, 1.2));
  const sun = new THREE.DirectionalLight(0xffffff, 1.6);
  sun.position.set(-0.6, 1, 0.8);
  scene.add(sun);
  const stemMat = new THREE.MeshBasicMaterial({ color: 0x5a6a2e });
  const headMat = new THREE.MeshLambertMaterial({ color: 0x6a4a2a, flatShading: true });
  const reeds = [];
  [[-6, 16, 0], [-1, 22, 1], [3, 19, 1], [7, 13, 0]].forEach(([x, hgt, head], i) => {
    const g = new THREE.Group();
    g.position.set(x, -13, 0);
    const stem = new THREE.Mesh(new THREE.PlaneGeometry(1, hgt), stemMat);
    stem.position.y = hgt / 2;
    g.add(stem);
    if (head) {
      const h = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 5, 6), headMat);
      h.position.y = hgt - 4;
      g.add(h);
    } else {   // a blade leaf, bent
      stem.rotation.z = 0.15 * (x < 0 ? 1 : -1);
    }
    g.userData.ph = i * 0.8;
    scene.add(g);
    reeds.push(g);
  });
  return (t) => {
    const a = t * Math.PI * 2;
    for (const g of reeds) g.rotation.z = Math.sin(a + g.userData.ph) * 0.09;
  };
}
