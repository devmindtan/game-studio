// blade-orbit-3d-iii: Lốc dao bậc III drawn in 3D (candidate beside blade-orbit-iii, not in the game yet).
// Same as the 2D tier: 4 daggers on a circle of radius 38 px round the hero's centre, 8-frame "spin" loop, same
// frame and hitbox; each dagger is a lit steel blade that rolls on its own axis as it flies, with a trail.
export const config = {
  w: 100, h: 100, frames: 8, fps: 14, loop: true, pivot: [50, 50], alpha_cut: 100, colors: 10, anim: "spin", outline: "14111c",
  hitbox: {shape: "circle", center: [50, 50], active: [0, 7], radius: 46, inner: 28},
};
const N = 4, R = 38, TRAIL = 0xc38df5;

export function setup(THREE, scene) {
  scene.add(new THREE.AmbientLight(0x8890a8, 1.2));
  const sun = new THREE.DirectionalLight(0xffffff, 2.6);
  sun.position.set(-0.5, 0.8, 1);
  scene.add(sun);
  const steel = new THREE.MeshLambertMaterial({ color: 0xd8dde8, flatShading: true });
  const dark = new THREE.MeshLambertMaterial({ color: 0x4a3a52, flatShading: true });
  const gold = new THREE.MeshLambertMaterial({ color: 0xc8a048, flatShading: true });
  const daggers = [];
  for (let k = 0; k < N; k++) {
    const g = new THREE.Group();          // dagger along +y, tip up
    const blade = new THREE.Mesh(new THREE.OctahedronGeometry(1, 0), steel);
    blade.scale.set(3.2, 7.8, 1); blade.position.y = 4;
    const guard = new THREE.Mesh(new THREE.BoxGeometry(9, 1.8, 2.4), gold);
    guard.position.y = -2;
    const grip = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 4, 6), dark);
    grip.position.y = -4.6;
    g.add(blade, guard, grip);
    const roll = new THREE.Group(); roll.add(g);
    scene.add(roll);
    const trail = [];
    if (TRAIL !== null) {
      for (let t = 1; t <= 7; t++) {
        const m = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.5), new THREE.MeshBasicMaterial({ color: TRAIL }));
        scene.add(m); trail.push(m);
      }
    }
    daggers.push({ roll, g, trail });
  }
  return (t) => {
    const turn = t * Math.PI * 2 * 2 / N;   // the ring turns 2/N of a circle per loop: N-fold symmetry, seamless
    daggers.forEach((d, k) => {
      const a = turn + k * Math.PI * 2 / N;
      d.roll.position.set(Math.cos(a) * R, -Math.sin(a) * R, 0);
      d.roll.rotation.set(0, 0, -a);          // tip forward along the motion (counter-clockwise on screen)
      d.g.rotation.y = Math.sin(t * Math.PI * 2 + k) * 1.05;   // rock ±60° on its own axis: the flat catches the light, never edge-on
      d.trail.forEach((m, i) => {
        const b = a - (i + 1) * 0.06;
        m.position.set(Math.cos(b) * R, -Math.sin(b) * R, -1);
      });
    });
  };
}
