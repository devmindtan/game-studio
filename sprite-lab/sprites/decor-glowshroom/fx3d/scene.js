// decor-glowshroom: Rừng Âm U - three small mushrooms whose violet caps glow and dim (seamless loop), a few spores
// rising. Ground decor, does not block.
export const config = { w: 24, h: 24, frames: 12, fps: 6, loop: true, pivot: [12, 20], alpha_cut: 110, colors: 7 };

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0x4a5a50, 1.0));
  const sun = new THREE.DirectionalLight(0xc8d0ff, 1.4);
  sun.position.set(-0.6, 1, 0.8);
  scene.add(sun);
  const caps = [];
  const stemMat = new THREE.MeshLambertMaterial({ color: 0xc8c0a8, flatShading: true });
  [[-5, 0.8, 0], [1, 1.2, 1], [6, 0.7, 2]].forEach(([x, s, i]) => {
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(1, 1.3, 5, 6), stemMat);
    stem.position.set(x, -6 + 2.5 * s, 0); stem.scale.setScalar(s);
    scene.add(stem);
    const mat = new THREE.MeshLambertMaterial({ color: 0x6a4f98, emissive: 0x8a6fb8, emissiveIntensity: 0.3, flatShading: true });
    const cap = new THREE.Mesh(new THREE.SphereGeometry(3.6, 8, 4, 0, Math.PI * 2, 0, Math.PI / 2), mat);
    cap.position.set(x, -6 + 5 * s, 0); cap.scale.set(s, s * 0.8, s);
    cap.rotation.x = 0.35;
    cap.userData.ph = i * 2.1;
    scene.add(cap);
    caps.push(cap);
  });
  const spores = [];
  for (let i = 0; i < 3; i++) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0xc8b0f0 }));
    m.userData = { x: -5 + i * 5.5, ph: i / 3 };
    scene.add(m);
    spores.push(m);
  }
  return (t) => {
    const a = t * Math.PI * 2;
    for (const c of caps) c.material.emissiveIntensity = 0.25 + 0.55 * (0.5 + 0.5 * Math.sin(a + c.userData.ph));
    for (const m of spores) {
      const u = (t + m.userData.ph) % 1;
      m.visible = u < 0.8;
      m.position.set(Math.round(m.userData.x + Math.sin(u * 6) * 1.5), Math.round(-1 + u * 10), 2);
    }
  };
}
