"""Episode-driven Three.js + HyperFrames film builder.

Reads `<run>/episode.json` (shots, camera rigs, palettes, events) and renders one
composition per shot with the same kit and template as `shortfilm.py`. New
episodes only need a scene registry entry plus the JSON; nothing here is specific
to one subject.

CLI:
    python film_builder.py build   run=<run dir> [width=1080] [height=1920]
    python film_builder.py render  run=<run dir> [only=k01,k02] [quality=delivery] [subdir=renders]
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import shortfilm  # kit, template, vendor path

FPS = 24
HYPERFRAMES = "hyperframes@0.10.36"


# --- reusable scene registry -------------------------------------------------------------
# Every builder returns {update(frame)} and uses only kit helpers, so a new episode is
# new entries here plus episode.json.
SCENE_JS = r"""
const ENVS = {};

function cyl(rt, rb, h, material, x, y, z, parent) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, 28), material);
  m.position.set(x, y, z);
  m.castShadow = true; m.receiveShadow = true;
  (parent || scene).add(m);
  return m;
}
function reel(parent, r, color, x, y, z) {
  const g = new THREE.Group();
  g.position.set(x, y, z);
  const hub = cyl(r, r, 0.05, M(color, { r: 0.45, m: 0.5 }), 0, 0, 0, g);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(r * 0.82, r * 0.10, 10, 30), M(color, { r: 0.5, m: 0.4 }));
  rim.position.set(0, 0, 0.03);
  g.add(rim);
  (parent || scene).add(g);
  return { group: g, hub };
}

ENVS.cam_lab_1975 = function () {
  lights(1.9, 0.75, 9, 42);
  ground(30, 30, P.ground, 0.85);
  box(5.2, 3.4, 0.3, M("#2a313a", { r: 0.95 }), 0, 1.7, -2.6);
  box(3.4, 0.14, 1.5, M("#3a2d20", { r: 0.7 }), 0, 0.92, 0);
  for (const sx of [-1.5, 1.5]) for (const sz of [-0.6, 0.6]) {
    box(0.12, 0.9, 0.12, M("#2a231a", { r: 0.8 }), sx, 0.45, sz);
  }
  box(0.72, 0.40, 0.52, M("#4a5058", { r: 0.5, m: 0.35 }), 0.05, 1.19, 0);
  const lens = cyl(0.13, 0.15, 0.24, M("#20242a", { r: 0.3, m: 0.6 }), 0.05, 1.19, 0.36);
  lens.rotation.x = Math.PI / 2;
  const glass = cyl(0.10, 0.10, 0.02, new THREE.MeshStandardMaterial({
    color: 0x0a1418, emissive: new THREE.Color("#7fd0e8"), emissiveIntensity: 0.9, roughness: 0.2
  }), 0.05, 1.19, 0.49);
  glass.rotation.x = Math.PI / 2;
  const rl = reel(scene, 0.13, "#c8ccd2", -0.28, 1.42, -0.05);
  rl.group.rotation.x = Math.PI / 2;
  box(0.9, 0.62, 0.42, M("#151a20", { r: 0.5, m: 0.2 }), -1.35, 1.30, -0.2);
  plane(0.66, 0.36, new THREE.MeshStandardMaterial({
    color: 0x061014, emissive: new THREE.Color("#57d08a"), emissiveIntensity: 1.1, roughness: 0.3
  }), -1.35, 1.36, 0.015);
  const eng = person("#e4e8ec", "#d8b498", "#2a2f38");
  eng.position.set(-1.15, 0, 0.30);
  eng.rotation.y = 0.85;
  scene.add(eng);
  const lamp = new THREE.PointLight(0xffe0b0, 20, 8, 2);
  lamp.position.set(0.8, 2.1, 1.0);
  scene.add(lamp);
  return {
    update(frame) {
      const t = frame / FPS;
      rl.hub.rotation.y = t * 1.6;
      eng.rotation.y = 0.85 + Math.sin(t * 0.7) * 0.08;
      eng.userData.arms[1].rotation.x = -0.9 + Math.sin(t * 1.4) * 0.12;
      glass.material.emissiveIntensity = 0.9 + Math.sin(t * 3.0) * 0.15;
    },
  };
};

ENVS.eastman_1888 = function () {
  lights(1.7, 0.7, 8, 38);
  ground(30, 30, "#2a2015", 0.9);
  box(6.0, 3.6, 0.3, M("#3a2c1c", { r: 0.95 }), 0, 1.8, -2.4);
  plane(2.2, 0.7, new THREE.MeshBasicMaterial({
    map: textTexture("1888", 512, 160, "#f0dcae", "#2a1d10", 120)
  }), 0, 3.0, -2.23);
  box(2.6, 0.2, 1.1, M("#5a4026", { r: 0.75 }), 0, 0.95, 0);
  const cam = new THREE.Group();
  box(0.5, 0.42, 0.10, M("#2f2418", { r: 0.6 }), 0, 1.32, 0, cam);
  const bellows = cyl(0.16, 0.24, 0.5, M("#1c1610", { r: 0.9 }), 0, 1.30, 0.28, cam);
  bellows.rotation.x = Math.PI / 2;
  const lensRing = cyl(0.11, 0.11, 0.04, M("#3a2f22", { r: 0.4, m: 0.5 }), 0, 1.30, 0.55, cam);
  lensRing.rotation.x = Math.PI / 2;
  for (const a of [-1, 0, 1]) {
    const leg = box(0.05, 1.35, 0.05, M("#33281a", { r: 0.8 }), 0, 0.62, 0, cam);
    leg.rotation.z = a * 0.22;
    leg.position.x = a * 0.26;
    leg.position.z = a * 0.10;
  }
  cam.position.set(0.25, 0, -0.15);
  scene.add(cam);
  const keeper = person("#c9b18a", "#dcbb9a", "#3a2c1c");
  keeper.position.set(-1.0, 0, -0.85);
  scene.add(keeper);
  const lamp = new THREE.PointLight(0xffd9a0, 16, 9, 2);
  lamp.position.set(1.6, 2.2, 1.2);
  scene.add(lamp);
  return {
    update(frame) {
      const t = frame / FPS;
      keeper.rotation.y = Math.sin(t * 0.6) * 0.15;
      keeper.userData.arms[0].rotation.x = -0.5 + Math.sin(t * 1.1) * 0.1;
    },
  };
};

ENVS.film_factory = function () {
  lights(1.9, 0.8, 14, 50);
  ground(60, 60, P.ground, 0.9);
  const reels = [];
  for (const side of [-1, 1]) {
    for (let i = 0; i < 4; i += 1) {
      const z = 1 - i * 3.2;
      box(1.6, 2.2, 2.4, M("#2c323a", { r: 0.8 }), 2.6 * side, 1.1, z);
      box(1.3, 0.5, 0.1, new THREE.MeshStandardMaterial({
        color: 0x0d1218, emissive: new THREE.Color("#ffcf8a"), emissiveIntensity: 0.7
      }), 2.6 * side, 1.6, z + 1.22);
      const r = reel(scene, 0.42, "#b8bec6", 1.55 * side, 1.5, z);
      r.group.rotation.y = side * Math.PI / 2;
      reels.push(r);
    }
  }
  box(3.0, 0.12, 12.0, M("#22282f", { r: 0.7 }), 0, 0.75, -3);
  box(0.5, 0.75, 12.0, M("#2a3038", { r: 0.8 }), -1.5, 0.38, -3);
  box(0.5, 0.75, 12.0, M("#2a3038", { r: 0.8 }), 1.5, 0.38, -3);
  const items = [];
  for (let i = 0; i < 8; i += 1) {
    const b = box(0.42, 0.16, 0.30, M("#c9a25e", { r: 0.7 }), -0.9 + (i % 2) * 0.5, 0.9, 1 - i * 1.4);
    items.push(b);
  }
  const w1 = person("#3f6f86", "#d4b096", "#232a33");
  w1.position.set(-0.7, 0, 1.2);
  scene.add(w1);
  const w2 = person("#8a5a3c", "#d8b498", "#2a3038");
  w2.position.set(0.8, 0, -2.2);
  w2.rotation.y = Math.PI;
  scene.add(w2);
  return {
    update(frame) {
      const t = frame / FPS;
      for (const r of reels) r.hub.rotation.y = t * 2.2;
      for (let i = 0; i < items.length; i += 1) {
        items[i].position.z = 1.4 - ((i * 1.4 + t * 0.8) % 11.2);
      }
      walk(w1, t * 4.0, 0.45);
      w1.position.z = 1.2 - (frame / SHOT.frames) * 2.6;
      walk(w2, t * 4.0 + 1, 0.45);
      w2.position.z = -3.4 + (frame / SHOT.frames) * 2.4;
    },
  };
};

ENVS.film_decline = function () {
  lights(1.6, 0.65, 12, 46);
  ground(50, 50, P.ground, 0.9);
  box(18, 3.0, 0.3, M("#161b22", { r: 0.95 }), 0, 1.5, -3.2);
  const heights = [3.0, 2.5, 2.0, 1.55, 1.15, 0.8, 0.5];
  const bars = [];
  for (let i = 0; i < heights.length; i += 1) {
    const b = box(0.85, 1, 0.85, M(i > 3 ? "#8d4a3f" : "#3f6f86", { r: 0.6, m: 0.15 }), 0, 0, 0);
    b.userData = { h: heights[i], x: -4.5 + i * 1.5 };
    b.position.set(b.userData.x, 0.05, -1.4);
    bars.push(b);
  }
  const crates = [];
  for (let i = 0; i < 6; i += 1) {
    crates.push(box(0.7, 0.5, 0.6, M("#6b5334", { r: 0.85 }), -3.4 + i * 1.4, 0.3, 1.6));
  }
  const worker = person(P.subject, "#d6b396", "#222831");
  worker.position.set(3.6, 0, 1.3);
  scene.add(worker);
  return {
    update(frame) {
      const p = frame / SHOT.frames;
      const t = frame / FPS;
      for (const b of bars) {
        const h = Math.max(0.08, b.userData.h * (1 - 0.65 * p));
        b.scale.y = h;
        b.position.y = 0.05 + h / 2;
      }
      for (let i = 0; i < crates.length; i += 1) {
        crates[i].visible = !(i < 3 && p > 0.55);
      }
      worker.userData.arms[0].rotation.x = -0.4 + Math.sin(t * 1.2) * 0.15;
    },
  };
};

ENVS.easy_share = function () {
  lights(1.9, 0.8, 10, 40);
  ground(36, 36, P.ground, 0.9);
  box(7, 3.2, 0.3, M("#1c2128", { r: 0.95 }), 0, 1.6, -2.0);
  box(5.2, 0.14, 1.6, M("#2c333c", { r: 0.7 }), 0, 0.95, 0);
  for (const sx of [-2.4, 2.4]) box(0.14, 0.95, 0.14, M("#222830", { r: 0.8 }), sx, 0.47, 0);
  plane(1.5, 0.42, new THREE.MeshBasicMaterial({
    map: textTexture("EasyShare", 640, 160, "#0e1418", "#9fd8ea", 78)
  }), 0, 2.1, -1.83);
  for (let i = 0; i < 4; i += 1) {
    const x = -1.65 + i * 1.1;
    box(0.62, 0.34, 0.14, M("#2a3138", { r: 0.45, m: 0.3 }), x, 1.20, 0.1);
    const lens = cyl(0.10, 0.10, 0.10, M("#11161a", { r: 0.3, m: 0.6 }), x, 1.20, 0.22);
    lens.rotation.x = Math.PI / 2;
    plane(0.16, 0.12, new THREE.MeshStandardMaterial({
      color: 0x0a1014, emissive: new THREE.Color("#8ecfe0"), emissiveIntensity: 0.8
    }), x + 0.19, 1.24, 0.172);
    box(0.04, 0.06, 0.04, M("#1b2026", { r: 0.6 }), x - 0.22, 1.40, 0.1);
  }
  const key = new THREE.PointLight(0xcfe4f2, 16, 8, 2);
  key.position.set(1.6, 2.1, 1.4);
  scene.add(key);
  return {
    update(frame) {
      const t = frame / FPS;
      key.intensity = 15 + Math.sin(t * 2.0) * 2;
    },
  };
};

ENVS.pocket_cameras = function () {
  lights(1.5, 0.6, 10, 42);
  ground(38, 38, P.ground, 0.85);
  const phone = new THREE.Group();
  box(1.15, 2.05, 0.09, M("#0c1016", { r: 0.35, m: 0.4 }), 0, 0, 0, phone);
  const screen = plane(1.02, 1.88, new THREE.MeshStandardMaterial({
    color: 0x081018, emissive: new THREE.Color("#5fc8e8"), emissiveIntensity: 0.85, roughness: 0.25
  }), 0, 0, 0.05);
  phone.add(screen);
  const glyph = plane(0.5, 0.5, new THREE.MeshBasicMaterial({
    map: textTexture("O", 256, 256, "#dff6ff", "#0a1820", 190), transparent: true, opacity: 0.9
  }), 0, 0.35, 0.052);
  phone.add(glyph);
  phone.position.set(0.9, 1.25, 0.2);
  phone.rotation.y = -0.30;
  scene.add(phone);
  box(0.9, 0.22, 0.7, M("#1a2028", { r: 0.8 }), 0.9, 0.11, 0.2);
  const cams = [];
  for (let i = 0; i < 6; i += 1) {
    const g = new THREE.Group();
    box(0.55, 0.34, 0.16, M("#9aa3ad", { r: 0.5, m: 0.2 }), 0, 0, 0, g);
    const l = cyl(0.10, 0.10, 0.12, M("#1a1f24", { r: 0.3, m: 0.6 }), 0, 0, 0.13, g);
    l.rotation.x = Math.PI / 2;
    g.position.set(-2.2 + i * 0.85, 0.35, 1.4 + (i % 2) * 0.5);
    g.rotation.y = 0.2 - i * 0.08;
    scene.add(g);
    cams.push(g);
  }
  const glow = new THREE.PointLight(0x7fd8f0, 20, 9, 2);
  glow.position.set(0.9, 1.6, 1.2);
  scene.add(glow);
  return {
    update(frame) {
      const t = frame / FPS;
      const p = frame / SHOT.frames;
      phone.position.x = 0.9 - p * 0.5;
      glyph.material.opacity = 0.55 + Math.sin(t * 2.4) * 0.25;
      screen.material.emissiveIntensity = 0.85 + Math.sin(t * 1.8) * 0.12;
      for (let i = 0; i < cams.length; i += 1) {
        const k = 1 - 0.85 * Math.min(1, Math.max(0, p * 1.5 - i * 0.12));
        cams[i].scale.setScalar(0.6 + 0.4 * k);
        cams[i].position.y = 0.35 * (0.4 + 0.6 * k);
        cams[i].rotation.z = (1 - k) * 0.5;
      }
    },
  };
};

ENVS.patents = function () {
  lights(1.7, 0.65, 12, 44);
  ground(44, 44, P.ground, 0.88);
  box(14, 4.2, 0.3, M("#171c22", { r: 0.95 }), 0, 2.1, -2.6);
  for (let row = 0; row < 3; row += 1) {
    for (let col = 0; col < 8; col += 1) {
      plane(1.15, 1.0, new THREE.MeshStandardMaterial({
        map: textTexture("PATENT", 256, 220, "#2a2a26", "#e8e2d2", 46), roughness: 0.9
      }), -5.6 + col * 1.6, 3.2 - row * 1.15, -2.42);
    }
  }
  const coins = [];
  const geo = new THREE.CylinderGeometry(0.16, 0.16, 0.035, 20);
  for (let i = 0; i < 30; i += 1) {
    const c = new THREE.Mesh(geo, M("#e6b64c", { r: 0.3, m: 0.85 }));
    c.position.set(-3.3 + (i % 6) * 0.42, 0.05, 1.9 - Math.floor(i / 6) * 0.42);
    c.castShadow = true;
    scene.add(c);
    coins.push(c);
  }
  const analyst = person(P.subject, "#d8b498", "#222831");
  analyst.position.set(2.8, 0, 1.2);
  analyst.rotation.y = -0.5;
  scene.add(analyst);
  return {
    update(frame) {
      const p = frame / SHOT.frames;
      const t = frame / FPS;
      const shown = Math.floor(Math.min(1, p * 1.2) * coins.length);
      for (let i = 0; i < coins.length; i += 1) {
        coins[i].visible = i < shown;
        coins[i].position.y = 0.05 + (i % 3) * 0.04;
        coins[i].rotation.y = t * 0.6 + i;
      }
      analyst.userData.arms[0].rotation.x = -0.5 + Math.sin(t * 1.0) * 0.12;
    },
  };
};

ENVS.chapter_11 = function () {
  lights(1.2, 0.5, 9, 36);
  ground(32, 32, P.ground, 0.9);
  box(9, 4, 0.3, M("#12161c", { r: 0.95 }), 0, 2, -2.6);
  box(4.4, 0.14, 1.9, M("#241f19", { r: 0.7 }), 0, 0.92, 0);
  for (const sx of [-1.9, 1.9]) box(0.16, 0.9, 0.16, M("#1c1813", { r: 0.8 }), sx, 0.46, 0);
  for (let i = 0; i < 5; i += 1) {
    box(0.62, 0.9, 0.62, M("#2a323b", { r: 0.85 }), -2.4 + i * 1.2, 0.45, -1.05);
    box(0.62, 0.95, 0.14, M("#303944", { r: 0.85 }), -2.4 + i * 1.2, 1.05, -1.32);
  }
  const paper = plane(1.9, 1.25, new THREE.MeshStandardMaterial({
    map: textTexture("CHAPTER 11", 640, 420, "#7a1f1f", "#efe7d6", 86), roughness: 0.92
  }), 0.2, 1.0, 0.1);
  paper.rotation.x = -Math.PI / 2;
  paper.rotation.z = 0.06;
  const lamp = new THREE.PointLight(0xffdcae, 20, 8, 2);
  lamp.position.set(0.6, 2.3, 0.9);
  scene.add(lamp);
  box(0.9, 0.35, 0.6, M("#3a1c1c", { r: 0.8 }), -1.4, 1.25, 0.6);
  return {
    update(frame) {
      const t = frame / FPS;
      lamp.intensity = 19 + Math.sin(t * 2.2) * 1.5;
    },
  };
};

ENVS.patent_sale = function () {
  lights(1.6, 0.65, 11, 44);
  ground(44, 44, P.ground, 0.8, 0.12);
  box(5.0, 0.14, 1.6, M("#2a2118", { r: 0.7 }), 0, 0.92, 0.1);
  for (const sx of [-2.2, 2.2]) box(0.16, 0.9, 0.16, M("#1e1812", { r: 0.8 }), sx, 0.46, 0.1);
  const seller = person("#4a5d70", "#d2ae92", "#242a31");
  seller.position.set(-1.5, 0, 1.35);
  seller.rotation.y = Math.PI;
  scene.add(seller);
  const buyer = person("#8a6b4a", "#dcbb9a", "#2a2f38");
  buyer.position.set(1.5, 0, 1.35);
  buyer.rotation.y = Math.PI;
  scene.add(buyer);
  const doc = plane(0.7, 0.9, new THREE.MeshStandardMaterial({
    map: textTexture("PATENTS", 256, 320, "#20242a", "#f2ead8", 40), roughness: 0.9, side: THREE.DoubleSide
  }), 0, 1.45, 1.1);
  doc.rotation.x = -0.5;
  const left = box(1.10, 2.2, 1.10, M("#141a21", { r: 0.85 }), -0.86, 1.1, -1.35);
  plane(1.00, 1.00, new THREE.MeshStandardMaterial({
    map: textTexture("525M", 512, 512, "#f0d9a0", "#141a21", 190), roughness: 0.85
  }), -0.86, 1.32, -0.79);
  const right = box(1.10, 2.2, 1.10, M("#141a21", { r: 0.85 }), 0.86, 1.1, -1.35);
  plane(1.00, 1.00, new THREE.MeshStandardMaterial({
    map: textTexture("2013", 512, 512, "#cfd6de", "#141a21", 160), roughness: 0.85
  }), 0.86, 1.32, -0.79);
  const upl = new THREE.PointLight(0xffd9a0, 20, 12, 2);
  upl.position.set(0, 0.8, 2.4);
  scene.add(upl);
  return {
    update(frame) {
      const p = frame / SHOT.frames;
      const t = frame / FPS;
      doc.position.x = -0.85 + p * 0.95;
      doc.position.z = 1.2 - Math.sin(p * Math.PI) * 0.15;
      doc.rotation.z = Math.sin(p * Math.PI) * 0.25;
      seller.userData.arms[1].rotation.x = -0.9 - Math.sin(p * Math.PI) * 0.5;
      buyer.userData.arms[0].rotation.x = -0.9 - Math.sin(p * Math.PI) * 0.5;
      left.rotation.y = Math.sin(t * 0.5) * 0.04;
      right.rotation.y = Math.sin(t * 0.5 + 1) * 0.04;
    },
  };
};

ENVS.still_alive = function () {
  lights(1.8, 0.7, 12, 46);
  ground(40, 40, P.ground, 0.85);
  box(10, 4.0, 0.3, M("#1a2028", { r: 0.95 }), 0, 2, -3.0);
  plane(3.4, 0.58, new THREE.MeshBasicMaterial({
    map: textTexture("MOTION PICTURE FILM", 1024, 160, "#e8c07a", "#12161c", 60)
  }), 0, 3.3, -2.83);
  const reelG = new THREE.Group();
  reelG.position.set(-1.2, 1.5, 0.2);
  reelG.rotation.x = Math.PI / 2;
  const hub = cyl(0.75, 0.75, 0.10, M("#2c323a", { r: 0.45, m: 0.5 }), 0, 0, 0, reelG);
  for (let i = 0; i < 3; i += 1) {
    const hole = cyl(0.17, 0.17, 0.12, M("#0b0f14", { r: 0.8 }), Math.cos(i * 2.094) * 0.45, Math.sin(i * 2.094) * 0.45, 0, reelG);
    hole.castShadow = false;
  }
  scene.add(reelG);
  box(0.14, 1.1, 0.5, M("#20262e", { r: 0.8 }), -1.2, 0.55, 0.2);
  const strip = box(2.4, 0.04, 0.26, M("#c9a25e", { r: 0.6 }), 0.6, 1.05, 0.5);
  strip.rotation.y = 0.1;
  box(2.2, 1.1, 1.3, M("#2a3038", { r: 0.75 }), 1.6, 0.55, -0.6);
  box(1.6, 0.5, 0.08, new THREE.MeshStandardMaterial({
    color: 0x0c1218, emissive: new THREE.Color("#ffd9a0"), emissiveIntensity: 0.7
  }), 1.6, 0.75, 0.07);
  const operator = person(P.subject, "#d8b498", "#222831");
  operator.position.set(2.7, 0, 1.0);
  operator.rotation.y = -0.7;
  scene.add(operator);
  const warm = new THREE.PointLight(0xffd7a0, 22, 12, 2);
  warm.position.set(0.4, 2.4, 1.6);
  scene.add(warm);
  return {
    update(frame) {
      const t = frame / FPS;
      hub.rotation.y = t * 0.9;
      operator.userData.arms[0].rotation.x = -0.45 + Math.sin(t * 1.0) * 0.14;
      strip.position.x = 0.6 + Math.sin(t * 0.8) * 0.06;
    },
  };
};
"""


def load_episode(run_dir):
    run_dir = Path(run_dir)
    return json.loads((run_dir / "episode.json").read_text(encoding="utf8"))


def shot_doc(shot, width, height, fps):
    doc = dict(shot)
    doc.update({
        "width": width, "height": height, "fps": fps,
        "frames": shot["end"] - shot["start"],
        "duration": round((shot["end"] - shot["start"]) / fps, 6),
        "seed": int("".join(ch for ch in shot["shot_id"] if ch.isdigit()) or "1") * 7919,
    })
    doc.pop("start", None)
    doc.pop("end", None)
    return doc


def html_for(shot, width, height, fps):
    if shot.get("asset_scene"):
        import asset_compiler
        return asset_compiler.html_for(shot, width, height, fps)
    doc = shot_doc(shot, width, height, fps)
    return (shortfilm.TEMPLATE
            .replace("__KIT__", shortfilm.KIT_JS.replace("/*__SHOT__*/", json.dumps(doc, sort_keys=True)))
            .replace("__ENVS__", SCENE_JS)
            .replace("__WIDTH__", str(width))
            .replace("__HEIGHT__", str(height))
            .replace("__FPS__", str(fps))
            .replace("__DURATION__", f"{doc['duration']:g}")
            .replace("__GROUND__", shot["palette"]["ground"]))


def write_project(run_dir, episode, shot, width, height):
    if shot.get("asset_scene"):
        import asset_compiler
        return asset_compiler.write_project(run_dir, shot, width, height,
                                            int(episode.get("fps", FPS)))
    out = Path(run_dir) / "scenes" / shot["shot_id"]
    (out / "vendor").mkdir(parents=True, exist_ok=True)
    for name in ("three.module.js", "three.core.js", "gsap.min.js"):
        source = shortfilm.VENDOR / name
        if not source.exists():
            raise FileNotFoundError("vendored dependency is missing: " + str(source))
        target = out / "vendor" / name
        if not target.exists():
            target.write_bytes(source.read_bytes())
    (out / "index.html").write_text(html_for(shot, width, height, episode["fps"]), encoding="utf8")
    (out / "shot.json").write_text(json.dumps(shot_doc(shot, width, height, episode["fps"]), indent=1), encoding="utf8")
    return out / "index.html"


def render_shot(run_dir, episode, shot, quality, subdir="renders"):
    if shot.get("asset_scene"):
        import asset_compiler
        return asset_compiler.render_shot(run_dir, episode, shot, quality, subdir)
    project_dir = Path(run_dir) / "scenes" / shot["shot_id"]
    output = Path(run_dir) / subdir / f"{shot['shot_id']}.mp4"
    output.parent.mkdir(parents=True, exist_ok=True)
    npx = shutil.which("npx") or shutil.which("npx.cmd") or "npx"
    cmd = [npx, "--yes", HYPERFRAMES, "render", "-f", str(episode["fps"]),
           "-o", str(output), "-q", quality, "--format", "mp4", str(project_dir)]
    subprocess.run(cmd, check=True)
    return output


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    args = dict(a.split("=", 1) for a in argv[2:] if "=" in a)
    run_dir = Path(args.get("run", ".")).resolve()
    episode = load_episode(run_dir)
    width = int(args.get("width", episode.get("width", 1080)))
    height = int(args.get("height", episode.get("height", 1920)))
    only = args.get("only")
    if cmd == "build":
        for shot in episode["shots"]:
            print(write_project(run_dir, episode, shot, width, height))
        return 0
    if cmd == "render":
        for shot in episode["shots"]:
            if only and shot["shot_id"] not in only.split(","):
                continue
            write_project(run_dir, episode, shot, width, height)
            print(render_shot(run_dir, episode, shot, args.get("quality", "delivery"),
                              args.get("subdir", "renders")))
        return 0
    print("unknown command: " + cmd)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
