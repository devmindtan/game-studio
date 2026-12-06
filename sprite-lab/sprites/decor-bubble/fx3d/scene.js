// decor-bubble: Đầm Lầy Độc - a toxic bubble swells on the mud, pops into droplets, then the mud is still a moment
// (seamless loop). Ground decor, does not block or hurt (poison pools are the obstacles' own).
export const config = { w: 24, h: 24, frames: 16, fps: 8, loop: true, pivot: [12, 16], alpha_cut: 110, colors: 6 };

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0xa0b080, 1.8));
  const sun = new THREE.DirectionalLight(0xffffff, 2.0);
  sun.position.set(-0.6, 1, 0.8);
  scene.add(sun);
  const bubble = new THREE.Mesh(new THREE.SphereGeometry(1, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2),
    new THREE.MeshLambertMaterial({ color: 0x7fa83c, flatShading: true }));
  bubble.position.y = -4;
  scene.add(bubble);
  const ring = new THREE.Mesh(new THREE.RingGeometry(0.7, 1, 16), new THREE.MeshBasicMaterial({ color: 0x5a7a30 }));
  ring.scale.set(1, 0.45, 1); ring.position.y = -4;
  scene.add(ring);
  const drops = [];
  for (let i = 0; i < 5; i++) {
    const d = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0xa9c66a }));
    d.userData.a = (i / 5) * Math.PI + 0.3;
    scene.add(d);
    drops.push(d);
  }
  return (t) => {
    const grow = Math.min(1, t / 0.45);         // 0-0.45 swell
    const pop = (t - 0.45) / 0.3;               // 0.45-0.75 droplets fly
    bubble.visible = t < 0.45;
    bubble.scale.set(1 + grow * 4, 1 + grow * 4.5, 1 + grow * 4);
    ring.visible = t >= 0.45 && t < 0.8;
    ring.scale.set(5 + Math.max(0, pop) * 4, (5 + Math.max(0, pop) * 4) * 0.45, 1);
    for (const d of drops) {
      d.visible = pop >= 0 && pop < 1;
      const r = 4 + pop * 6;
      d.position.set(Math.round(Math.cos(d.userData.a) * r), Math.round(-4 + Math.sin(d.userData.a) * r * 0.9 - pop * pop * 6), 1);
    }
  };
}
