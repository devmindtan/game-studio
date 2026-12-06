// __NAME__: pixel effect drawn with three.js (gamekit art fx3d).
// Edit this file, then: gamekit art fx3d render __NAME__  ->  gamekit art run __NAME__
//
// The renderer draws each frame at exactly w x h pixels, no antialiasing, so one three.js pixel = one sprite pixel.
// Camera is orthographic: x in [-w/2, w/2], y in [-h/2, h/2] (y up), so units are sprite pixels.
// Background is transparent; render.alpha_cut (0-255) makes soft edges hard, colors (0 = keep) quantizes.

export const config = {
  w: 64, h: 64,          // frame size in px
  frames: 12,            // frame count
  fps: 16,
  loop: false,
  pivot: [32, 32],       // anchor in the frame (px): where the game places the effect
  alpha_cut: 96,
  colors: 8,
  // outline: "1a1420",   // 1 px dark outline round every shape (like the lab's 2D sprites)
  // anim: "play",       // animation name the game asks for (e.g. "spin", "idle")
  // hitbox: {shape: "circle", center: [32, 32], radius: 20, active: [0, 11]},   // checked against the pixels
};

// setup(THREE, scene, camera) builds the scene once and returns update(t), t from 0 to 1 over the animation.
export function setup(THREE, scene, camera) {
  const ringMat = new THREE.MeshBasicMaterial({ color: 0xffd27a, transparent: true });
  const ring = new THREE.Mesh(new THREE.RingGeometry(0.8, 1, 48), ringMat);
  scene.add(ring);

  const core = new THREE.Mesh(new THREE.CircleGeometry(1, 32),
    new THREE.MeshBasicMaterial({ color: 0xfff4d6, transparent: true }));
  scene.add(core);

  const sparks = [];
  for (let i = 0; i < 10; i++) {
    const a = (i / 10) * Math.PI * 2 + (i % 2) * 0.3;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ color: 0xff8a3d, transparent: true }));
    m.userData.dir = new THREE.Vector2(Math.cos(a), Math.sin(a));
    m.userData.speed = 22 + (i % 3) * 4;
    scene.add(m);
    sparks.push(m);
  }

  return (t) => {
    const r = 4 + t * 24;
    ring.scale.setScalar(r);
    ringMat.opacity = 1 - t;
    core.scale.setScalar(Math.max(0.01, 9 * (1 - t * 2.2)));
    for (const s of sparks) {
      const d = s.userData.speed * Math.sqrt(t);
      s.position.set(s.userData.dir.x * d, s.userData.dir.y * d, 0);
      s.material.opacity = t < 0.85 ? 1 : 0;
    }
  };
}
