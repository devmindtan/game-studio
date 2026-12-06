// ice-shatter-3d: a frost burst - flat-shaded 3D ice crystals tumble outward from a cracking core,
// with a frost ring on the ground plane. Thử nghiệm gamekit art fx3d (2026-12-06), chưa promote.
// gamekit art fx3d render ice-shatter-3d

export const config = {
  w: 80, h: 80,
  frames: 14,
  fps: 16,
  loop: false,
  pivot: [40, 44],
  alpha_cut: 110,
  colors: 8,
};

export function setup(THREE, scene, camera) {
  scene.add(new THREE.AmbientLight(0x6f8fb8, 1.1));
  const sun = new THREE.DirectionalLight(0xffffff, 2.4);
  sun.position.set(-0.6, 1, 0.8);
  scene.add(sun);

  // frost ring lying on the ground, seen at an angle (squashed ellipse)
  const ringMat = new THREE.MeshBasicMaterial({ color: 0x9fe3ff, transparent: true, side: THREE.DoubleSide });
  const ringGeo = (inner) => new THREE.RingGeometry(inner, 1, 40);
  const ring = new THREE.Mesh(ringGeo(0.86), ringMat);

  // one white flash disc on the burst frame
  const flash = new THREE.Mesh(new THREE.CircleGeometry(1, 24), new THREE.MeshBasicMaterial({ color: 0xffffff }));
  scene.add(flash);
  ring.rotation.x = -1.15;
  ring.position.y = -6;
  scene.add(ring);

  // central crystal that cracks and vanishes
  const coreMat = new THREE.MeshLambertMaterial({ color: 0xc8f2ff, flatShading: true, transparent: true });
  const core = new THREE.Mesh(new THREE.OctahedronGeometry(9, 0), coreMat);
  core.scale.set(0.8, 1.4, 0.8);
  scene.add(core);

  // shards: stretched octahedra with their own spin axis
  const shardMat = new THREE.MeshLambertMaterial({ color: 0x7cc8f0, flatShading: true });
  const shards = [];
  const N = 9;
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2 + 0.35;
    const size = 3.4 + (i % 3) * 1.1;
    const m = new THREE.Mesh(new THREE.OctahedronGeometry(size, 0), shardMat);
    m.scale.set(0.75, 1.5, 0.75);
    m.userData = {
      dir: new THREE.Vector3(Math.cos(a), Math.sin(a) * 0.75 + 0.25, 0),
      speed: 26 + (i % 4) * 4,
      spin: new THREE.Vector3(1 + (i % 3), 2 - (i % 2), 0.5 + i * 0.3).normalize(),
      rate: 9 + (i % 5) * 2,
    };
    scene.add(m);
    shards.push(m);
  }

  return (t) => {
    // 0-0.2: core grows and glows; 0.2: burst; afterwards shards fly and fall, ring expands and fades
    const burst = Math.max(0, (t - 0.18) / 0.82);
    core.visible = t < 0.26;
    core.scale.set(0.8 + t * 1.5, 1.4 + t * 2, 0.8 + t * 1.5);
    core.rotation.y = t * 6;
    ring.scale.setScalar(6 + burst * 30);
    // fade by thinning the band, not by opacity (alpha_cut would drop it all at once)
    const inner = Math.min(0.985, 0.8 + burst * 0.2);
    ring.geometry.dispose(); ring.geometry = ringGeo(inner);
    ring.visible = burst > 0 && burst < 0.9;
    flash.visible = t >= 0.18 && t < 0.3;
    flash.scale.setScalar(14);
    for (const s of shards) {
      const u = s.userData;
      s.visible = burst > 0.08;
      const d = u.speed * Math.sqrt(burst);
      s.position.set(u.dir.x * d, u.dir.y * d - 16 * burst * burst, 0);
      s.setRotationFromAxisAngle(u.spin, burst * u.rate);
      const k = 1 - burst * 0.5;
      s.scale.set(0.75 * k, 1.5 * k, 0.75 * k);
    }
  };
}
