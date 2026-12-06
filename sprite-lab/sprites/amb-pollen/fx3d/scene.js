// amb-pollen: Đồng cỏ - a few pollen motes circling slowly (seamless loop). The game drifts the whole sprite with
// the wind and draws it faint (stages.json ambient.air); keep it sparse and pale so monsters and gems read first.
export const config = { w: 24, h: 24, frames: 16, fps: 8, loop: true, pivot: [12, 12], alpha_cut: 100, colors: 4 };

export function setup(THREE, scene) {
  const motes = [];
  const cols = [0xd8d29a, 0xc9c48a, 0xe6dfb0];
  for (let i = 0; i < 4; i++) {
    const s = i === 0 ? 2 : 1;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), new THREE.MeshBasicMaterial({ color: cols[i % 3] }));
    m.userData = { r: 3 + i * 2, ph: i * 1.7, k: i % 2 ? 1 : 2, cx: (i - 1.5) * 3, cy: (i % 2) * 3 - 1.5 };
    scene.add(m);
    motes.push(m);
  }
  return (t) => {
    const a = t * Math.PI * 2;
    for (const m of motes) {
      const u = m.userData;
      m.position.set(Math.round(u.cx + Math.cos(a * u.k + u.ph) * u.r), Math.round(u.cy + Math.sin(a + u.ph) * u.r * 0.6), 0);
    }
  };
}
