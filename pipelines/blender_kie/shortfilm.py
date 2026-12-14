"""Local Three.js + HyperFrames short film builder.

One composition per shot. Every frame is a pure function of its frame index, so
rendering is deterministic and a shot can be re-rendered without touching the
rest of the film. Nothing here calls the network, a paid provider or a cloud
renderer.

CLI:
    python shortfilm.py build   run=<run dir> [width=1080] [height=1920]
    python shortfilm.py render  run=<run dir> [only=s01,s02] [quality=delivery]
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENDOR = HERE / "spikes" / "threejs-previz" / "vendor"
HYPERFRAMES = "hyperframes@0.10.36"
FPS = 24
TOTAL_FRAMES = 1372

SHOTS = [
    {
        "shot_id": "s01",
        "env": "storefront_row",
        "start": 0, "end": 201,
        "beat": "b01",
        "palette": {"ground": "#0b1018", "subject": "#d8b48a", "accent": "#4a90a4"},
        "camera_path": "keys",
        "fov": 52,
        "camera": [
            {"f": 0, "pos": [3.1, 1.72, 2.4], "tgt": [-1.6, 2.35, -3.4]},
            {"f": 201, "pos": [0.2, 2.20, 11.5], "tgt": [0.0, 2.55, -9.0]},
        ],
        "events": {"lights_out_frame": 166, "lights_outlen": 32},
    },
    {
        "shot_id": "s02",
        "env": "store_interior",
        "start": 201, "end": 349,
        "beat": "b02",
        "palette": {"ground": "#1a1512", "subject": "#c9a06a", "accent": "#b5533c"},
        "camera_path": "keys",
        "camera": [
            {"f": 201, "pos": [0.0, 1.55, 5.4], "tgt": [0.0, 1.78, -6.0]},
            {"f": 349, "pos": [0.0, 1.52, 6.6], "tgt": [0.0, 1.72, -6.0]},
        ],
    },
    {
        "shot_id": "s03",
        "env": "counter_coins",
        "start": 349, "end": 507,
        "beat": "b03",
        "palette": {"ground": "#1d1a17", "subject": "#d9b98a", "accent": "#e0a458"},
        "camera_path": "keys",
        "camera": [
            {"f": 349, "pos": [1.75, 1.85, 3.60], "tgt": [0.10, 1.15, -0.30]},
            {"f": 507, "pos": [0.85, 1.55, 2.20], "tgt": [0.15, 1.12, -0.30]},
        ],
    },
    {
        "shot_id": "s04",
        "env": "shelves_moat",
        "start": 507, "end": 643,
        "beat": "b04",
        "palette": {"ground": "#141a20", "subject": "#b9c2cc", "accent": "#4a90a4"},
        "camera_path": "orbit",
        "orbit": {"center": [0.0, 0.0, 0.0], "r0": 11.5, "r1": 13.5,
                  "a0": -0.55, "a1": 0.55, "y0": 5.2, "y1": 7.4, "tgt_y": 1.2},
    },
    {
        "shot_id": "s05",
        "env": "living_room",
        "start": 643, "end": 765,
        "beat": "b05",
        "palette": {"ground": "#0e1620", "subject": "#d6b08e", "accent": "#3f7f9f"},
        "camera_path": "orbit",
        "orbit": {"center": [0.0, 0.85, -0.8], "r0": 4.6, "r1": 4.0,
                  "a0": 0.55, "a1": 0.90, "y0": 1.75, "y1": 1.55, "tgt_y": 0.85},
    },
    {
        "shot_id": "s06",
        "env": "tilted_store",
        "start": 765, "end": 938,
        "beat": "b06",
        "palette": {"ground": "#17141a", "subject": "#c8a37f", "accent": "#8d4a3f"},
        "camera_path": "keys",
        "camera": [
            {"f": 765, "pos": [-8.0, 3.4, 10.5], "tgt": [0.0, 2.8, 0.0]},
            {"f": 938, "pos": [7.0, 2.8, 9.5], "tgt": [0.0, 2.5, 0.0]},
        ],
        "events": {"online_frame": 60},
    },
    {
        "shot_id": "s07",
        "env": "empty_aisle",
        "start": 938, "end": 1075,
        "beat": "b07",
        "palette": {"ground": "#0d1117", "subject": "#cbb094", "accent": "#7f8c96"},
        "camera_path": "keys",
        "camera": [
            {"f": 938, "pos": [0.0, 1.25, 4.2], "tgt": [0.0, 1.30, -8.0]},
            {"f": 1075, "pos": [0.0, 1.35, -0.6], "tgt": [0.0, 1.25, -9.0]},
        ],
        "events": {"dim": True},
    },
    {
        "shot_id": "s08",
        "env": "paper_numbers",
        "start": 1075, "end": 1194,
        "beat": "b08",
        "palette": {"ground": "#101418", "subject": "#e8e2d6", "accent": "#d4a017"},
        "camera_path": "keys",
        "camera": [
            {"f": 1075, "pos": [1.30, 3.40, 5.10], "tgt": [0.0, 0.15, 0.0]},
            {"f": 1194, "pos": [-0.55, 1.30, 1.65], "tgt": [0.0, 0.10, 0.0]},
        ],
    },
    {
        "shot_id": "s09",
        "env": "two_numbers",
        "start": 1194, "end": TOTAL_FRAMES,
        "beat": "b09",
        "palette": {"ground": "#0a0d12", "subject": "#e8e2d6", "accent": "#d4a017"},
        "camera_path": "keys",
        "camera": [
            {"f": 1194, "pos": [0.40, 2.90, 13.5], "tgt": [0.0, 2.60, 0.0]},
            {"f": 1336, "pos": [0.0, 3.00, 15.5], "tgt": [0.0, 2.50, 0.0]},
            {"f": TOTAL_FRAMES, "pos": [0.0, 3.00, 15.5], "tgt": [0.0, 2.50, 0.0]},
        ],
    },
]

KIT_JS = r"""
const SHOT = /*__SHOT__*/;
const W = SHOT.width, H = SHOT.height, FPS = SHOT.fps, DUR = SHOT.frames / FPS;
const P = SHOT.palette;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const smooth = (u) => u * u * (3 - 2 * u);
function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rnd = mulberry32(SHOT.seed);

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.getElementById("root").appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(P.ground);
const camera = new THREE.PerspectiveCamera(SHOT.fov || 46, W / H, 0.05, 220);

const M = (color, o) => {
  o = o || {};
  return new THREE.MeshStandardMaterial({
    color: new THREE.Color(color),
    roughness: o.r === undefined ? 0.85 : o.r,
    metalness: o.m === undefined ? 0.04 : o.m,
    emissive: o.e ? new THREE.Color(o.e) : new THREE.Color(0x000000),
    emissiveIntensity: o.ei === undefined ? 1 : o.ei,
  });
};
function box(w, h, d, material, x, y, z, parent) {
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), material);
  mesh.position.set(x, y, z);
  mesh.castShadow = true; mesh.receiveShadow = true;
  (parent || scene).add(mesh);
  return mesh;
}
function plane(w, h, material, x, y, z, parent) {
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), material);
  mesh.position.set(x, y, z);
  (parent || scene).add(mesh);
  return mesh;
}
function textTexture(text, w, h, fg, bg, fontPx) {
  const c = document.createElement("canvas");
  c.width = w; c.height = h;
  const g = c.getContext("2d");
  g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.fillStyle = fg;
  g.font = "bold " + fontPx + 'px "Segoe UI", Arial, sans-serif';
  g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText(text, w / 2, h / 2);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}
function lights(keyIntensity, hemiIntensity, fogNear, fogFar) {
  scene.fog = new THREE.Fog(new THREE.Color(P.ground), fogNear, fogFar);
  scene.add(new THREE.HemisphereLight(0xd7e4ff, 0x1a1c22, hemiIntensity === undefined ? 0.75 : hemiIntensity));
  const key = new THREE.DirectionalLight(0xfff0d8, keyIntensity === undefined ? 2.0 : keyIntensity);
  key.position.set(-5, 9, 7);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  key.shadow.camera.left = -14; key.shadow.camera.right = 14;
  key.shadow.camera.top = 14; key.shadow.camera.bottom = -14;
  key.shadow.camera.far = 46;
  key.shadow.bias = -0.0008;
  scene.add(key);
  const rim = new THREE.DirectionalLight(0x8fb6d8, 0.55);
  rim.position.set(6, 4, -8);
  scene.add(rim);
  return key;
}
function ground(w, d, color, rough, metal) {
  const g = plane(w, d, M(color, { r: rough === undefined ? 0.92 : rough, m: metal === undefined ? 0.05 : metal }), 0, 0, 0);
  g.rotation.x = -Math.PI / 2;
  g.receiveShadow = true;
  return g;
}
function person(shirt, skin, trousers) {
  const g = new THREE.Group();
  const legs = [], arms = [];
  for (const s of [-1, 1]) {
    const pivot = new THREE.Group();
    pivot.position.set(0.11 * s, 0.86, 0);
    const geo = new THREE.CapsuleGeometry(0.085, 0.52, 4, 10);
    geo.translate(0, -0.30, 0);
    const leg = new THREE.Mesh(geo, M(trousers || "#242a33", { r: 0.9 }));
    leg.castShadow = true;
    pivot.add(leg); g.add(pivot); legs.push(pivot);
  }
  const torso = new THREE.Mesh(new THREE.CapsuleGeometry(0.21, 0.46, 6, 14), M(shirt, { r: 0.82 }));
  torso.position.y = 1.20; torso.castShadow = true; g.add(torso);
  for (const s of [-1, 1]) {
    const pivot = new THREE.Group();
    pivot.position.set(0.228 * s, 1.38, 0);
    const geo = new THREE.CapsuleGeometry(0.065, 0.44, 4, 10);
    geo.translate(0, -0.24, 0);
    const arm = new THREE.Mesh(geo, M(shirt, { r: 0.82 }));
    arm.castShadow = true;
    pivot.add(arm); g.add(pivot); arms.push(pivot);
  }
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.165, 22, 16), M(skin || "#d9b193", { r: 0.9 }));
  head.position.y = 1.66; head.castShadow = true; g.add(head);
  g.userData = { legs, arms };
  return g;
}
function walk(p, phase, amp) {
  const s = Math.sin(phase) * amp;
  p.userData.legs[0].rotation.x = s;
  p.userData.legs[1].rotation.x = -s;
  p.userData.arms[0].rotation.x = -s * 0.8;
  p.userData.arms[1].rotation.x = s * 0.8;
}
function sit(p) {
  p.userData.legs[0].rotation.x = -1.35;
  p.userData.legs[1].rotation.x = -1.35;
  p.userData.legs[0].position.z = -0.10;
  p.userData.legs[1].position.z = -0.10;
  p.userData.arms[0].rotation.x = -0.55;
  p.userData.arms[1].rotation.x = -0.55;
}
function shelfWall(width, height, depth, rows) {
  const group = new THREE.Group();
  const frame = M("#2b2f36", { r: 0.9 });
  box(width, 0.07, depth, frame, 0, height, 0, group);
  box(width, 0.07, depth, frame, 0, 0.09, 0, group);
  for (const s of [-1, 1]) box(0.07, height, depth, frame, (width / 2) * s, height / 2, 0, group);
  box(0.07, height, 0.05, frame, 0, height / 2, depth / 2, group);
  for (let r = 1; r < rows; r += 1) box(width, 0.05, depth, frame, 0, (height / rows) * r, 0, group);
  scene.add(group);
  return group;
}
function caseRow(width, y, count) {
  const geo = new THREE.BoxGeometry(0.075, 0.20, 0.135);
  const mesh = new THREE.InstancedMesh(geo, M("#ffffff", { r: 0.6 }), count);
  const colors = ["#c8d3dd", "#b7c6d6", "#d8c3a0", "#9fb4c6", "#c9b6a6", "#8fa8bd", "#e0cdb4"];
  const m = new THREE.Matrix4();
  const color = new THREE.Color();
  for (let i = 0; i < count; i += 1) {
    const x = -width / 2 + 0.10 + (i + 0.5) * ((width - 0.2) / count);
    m.makeTranslation(x, y, 0);
    mesh.setMatrixAt(i, m);
    mesh.setColorAt(i, color.set(colors[Math.floor(rnd() * colors.length)]));
  }
  mesh.instanceMatrix.needsUpdate = true;
  if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
  scene.add(mesh);
  return mesh;
}
"""

ENV_JS = r"""
const ENVS = {};
ENVS.storefront_row = function () {
  const key = lights(1.35, 0.5, 20, 78);
  ground(110, 110, P.ground, 0.35, 0.35);
  const sidewalkMat = M("#232932", { r: 0.82 });
  for (const s of [-1, 1]) {
    const walk = plane(3.6, 90, sidewalkMat, 4.6 * s, 0.012, -20);
    walk.rotation.x = -Math.PI / 2;
    walk.receiveShadow = true;
  }
  const windows = [];
  const signs = [];
  const awnings = [];
  for (const s of [-1, 1]) {
    for (let i = 0; i < 6; i += 1) {
      const z = 6 - i * 9.2;
      const faceX = 6.4 * s;
      const facade = box(0.6, 7.4, 8.4, M("#1a2028", { r: 0.92 }), faceX, 3.7, z);
      facade.castShadow = false;
      const inward = faceX > 0 ? -1 : 1;
      const glass = plane(6.4, 2.5, new THREE.MeshStandardMaterial({
        color: 0x0b1017, emissive: new THREE.Color("#ffcf9a"), emissiveIntensity: 1.0, roughness: 0.42
      }), faceX + inward * 0.32, 1.55, z);
      glass.rotation.y = inward * Math.PI / 2;
      glass.userData.base = 1.0;
      windows.push(glass);
      for (let m = 1; m < 5; m += 1) {
        box(0.05, 2.5, 0.07, M("#0d1218", { r: 0.8 }),
            faceX + inward * 0.34, 1.55, z - 3.2 + m * 1.28, scene);
      }
      const signGeo = new THREE.PlaneGeometry(6.0, 1.05);
      const sign = new THREE.Mesh(signGeo, new THREE.MeshBasicMaterial({
        map: textTexture(i % 4 === 3 ? "CLOSED" : "VIDEO", 1024, 192, "#e8c07a", "#12161c", 120)
      }));
      sign.position.set(faceX + inward * 0.32, 3.55, z);
      sign.rotation.y = inward * Math.PI / 2;
      scene.add(sign);
      signs.push(sign);
      const aw = box(0.9, 0.18, 7.0, M("#3a3026", { r: 0.9 }), faceX + inward * 0.75, 2.95, z);
      awnings.push(aw);
    }
  }
  const ev = SHOT.events || {};
  const outFrame = ev.lights_out_frame === undefined ? 1e9 : ev.lights_out_frame;
  const outLen = ev.lights_outlen || 30;
  const lampLights = [];
  for (const s of [-1, 1]) {
    for (let i = 0; i < 3; i += 1) {
      const z = 4 - i * 16;
      box(0.14, 5.4, 0.14, M("#2c323a", { r: 0.8 }), 3.9 * s, 2.7, z);
      const head = box(0.5, 0.12, 0.9, new THREE.MeshStandardMaterial({
        color: 0x2a3038, emissive: new THREE.Color("#ffd9a4"), emissiveIntensity: 1.2
      }), 3.9 * s, 5.42, z);
      lampLights.push(head);
      const lamp = new THREE.PointLight(0xffd7a0, 22, 22, 2);
      lamp.position.set(3.9 * s, 5.2, z);
      scene.add(lamp);
    }
  }
  const puddleMat = M("#131a24", { r: 0.08, m: 0.92 });
  for (let i = 0; i < 6; i += 1) {
    const p = plane(0.9 + rnd() * 0.8, 0.5 + rnd() * 0.4, puddleMat,
                    -2.6 + rnd() * 5.2, 0.014, 4 - rnd() * 26);
    p.rotation.x = -Math.PI / 2;
  }
  const endGlow = plane(22, 9, new THREE.MeshBasicMaterial({
    color: 0x14202c, transparent: true, opacity: 0.55
  }), 0, 3.2, -46);
  endGlow.rotation.y = 0;
  return {
    update(frame) {
      const e = smooth(clamp((frame - outFrame) / outLen, 0, 1));
      for (const w of windows) w.material.emissiveIntensity = w.userData.base * (1 - 0.94 * e);
      for (const s of signs) s.material.opacity = 1 - e * 0.55;
      for (const h of lampLights) h.material.emissiveIntensity = 1.2;
      key.intensity = 1.35 * (1 - 0.25 * e);
    },
  };
};

ENVS.store_interior = function () {
  lights(1.8, 0.75, 14, 50);
  ground(46, 46, "#241c15", 0.9);
  const ceil = plane(30, 30, M("#2a2620", { r: 0.95 }), 0, 4.6, 0);
  ceil.rotation.x = Math.PI / 2;
  for (let i = 0; i < 6; i += 1) {
    const z = 3.2 - i * 2.6;
    box(1.7, 0.06, 0.24, new THREE.MeshStandardMaterial({
      color: 0x3a3226, emissive: new THREE.Color("#ffe6bf"), emissiveIntensity: 1.5
    }), 0, 4.5, z);
    const l = new THREE.PointLight(0xffdcae, 11, 13, 2);
    l.position.set(0, 4.05, z);
    scene.add(l);
  }
  for (const side of [-1, 1]) {
    for (let w = 0; w < 2; w += 1) {
      const wall = shelfWall(6.4, 2.9, 0.55, 6);
      wall.position.set(1.85 * side, 0, -1.2 - w * 6.6);
      wall.rotation.y = side * Math.PI / 2;
      for (let r = 0; r < 5; r += 1) {
        const row = caseRow(5.9, 0.34 + r * 0.52, 46);
        row.position.set(1.52 * side, 0, -1.2 - w * 6.6);
        row.rotation.y = side * Math.PI / 2;
      }
    }
  }
  const shopper = person("#3f6f86", "#d4b096", "#232a33");
  shopper.position.set(0.35, 0, -3.6);
  scene.add(shopper);
  const tape = box(0.20, 0.26, 0.05, M("#e7d6b8", { r: 0.7 }), 0.52, 0.86, -3.45);
  return {
    update(frame) {
      const t = frame / FPS;
      shopper.position.z = -3.6 + (frame / SHOT.frames) * 1.8;
      walk(shopper, t * 5.2, 0.55);
      tape.position.z = shopper.position.z + 0.16;
      tape.position.y = 0.82 + Math.abs(Math.sin(t * 5.2)) * 0.03;
    },
  };
};

ENVS.counter_coins = function () {
  lights(1.9, 0.8, 10, 40);
  ground(40, 40, P.ground, 0.88);
  box(6.2, 0.06, 3.2, M("#2a241d", { r: 0.9 }), 0, 0.03, 0);
  box(9, 3.4, 0.28, M("#191510", { r: 0.95 }), 0, 1.7, -3.1);
  const backWall = shelfWall(7.0, 2.5, 0.45, 5);
  backWall.position.set(0, 0.1, -2.75);
  for (let r = 0; r < 4; r += 1) {
    const row = caseRow(6.4, 0.42 + r * 0.5, 40);
    row.position.set(0, 0.1, -2.62);
  }
  box(3.4, 1.02, 1.0, M("#3a2f24", { r: 0.82 }), 0, 0.51, -0.2);
  box(3.5, 0.07, 1.06, M("#584736", { r: 0.6 }), 0, 1.05, -0.2);
  box(0.62, 0.36, 0.5, M("#1e2329", { r: 0.6 }), 1.05, 1.27, -0.35);
  const screen = plane(0.5, 0.26, new THREE.MeshStandardMaterial({
    color: 0x0a1014, emissive: new THREE.Color("#7fd0e8"), emissiveIntensity: 1.4
  }), 1.05, 1.28, -0.09);
  screen.rotation.x = -0.35;
  const clerk = person(P.subject, "#e0bfa0", "#2b2620");
  clerk.position.set(-0.85, 0, -1.25);
  scene.add(clerk);
  const customer = person("#4a5d70", "#d2ae92", "#242a31");
  customer.position.set(1.85, 0, 0.55);
  customer.rotation.y = Math.PI * 0.75;
  scene.add(customer);
  const coins = [];
  const coinGeo = new THREE.CylinderGeometry(0.075, 0.075, 0.018, 18);
  for (let i = 0; i < 26; i += 1) {
    const c = new THREE.Mesh(coinGeo, M("#e6b64c", { r: 0.32, m: 0.85 }));
    c.position.set(-1.05 + (i % 13) * 0.165, 1.10, 0.10 + Math.floor(i / 13) * 0.20);
    c.castShadow = true;
    scene.add(c);
    coins.push(c);
  }
  const total = coins.length;
  return {
    update(frame) {
      const t = frame / FPS;
      const p = frame / SHOT.frames;
      clerk.rotation.x = -0.06 + Math.sin(t * 1.6) * 0.03;
      const shown = Math.floor(clamp(p * 1.25, 0, 1) * total);
      for (let i = 0; i < total; i += 1) {
        const c = coins[i];
        c.visible = i < shown;
        if (c.visible) {
          const local = clamp(p * 1.25 * total - i, 0, 1);
          c.position.y = 1.10 + (1 - smooth(local)) * 0.22;
          c.rotation.y = local * 6.283;
        }
      }
    },
  };
};

ENVS.shelves_moat = function () {
  lights(1.7, 0.6, 16, 62);
  ground(90, 90, P.ground, 0.9);
  const water = plane(26, 26, M("#0a1016", { r: 0.08, m: 0.9 }), 0, 0.02, 0);
  water.rotation.x = -Math.PI / 2;
  box(17, 0.5, 17, M("#232a32", { r: 0.9 }), 0, 0.25, 0);
  const walls = [];
  for (const s of [-1, 1]) {
    for (let i = 0; i < 4; i += 1) {
      const w = shelfWall(4.0, 3.2, 0.5, 5);
      w.position.set(-6.2 + i * 4.1, 0.5, s * 3.6);
      const w2 = shelfWall(4.0, 3.2, 0.5, 5);
      w2.position.set(s * 3.6, 0.5, -6.2 + i * 4.1);
      w2.rotation.y = Math.PI / 2;
      walls.push(w, w2);
    }
  }
  for (const w of walls) {
    for (let r = 0; r < 4; r += 1) {
      const row = caseRow(3.2, 0.28 + r * 0.62, 34);
      row.position.copy(w.position);
      row.rotation.y = w.rotation.y;
    }
  }
  const beacon = new THREE.PointLight(0x8fd0e0, 30, 26, 2);
  beacon.position.set(0, 6.5, 0);
  scene.add(beacon);
  for (const c of [[-5, 6.2, -5], [5, 6.2, 5], [0, 0.9, 0]]) {
    const fill = new THREE.PointLight(0xbcd6e8, 14, 18, 2);
    fill.position.set(c[0], c[1], c[2]);
    scene.add(fill);
  }
  return {
    update(frame) {
      const t = frame / FPS;
      beacon.intensity = 26 + Math.sin(t * 1.4) * 6;
    },
  };
};

ENVS.living_room = function () {
  const key = lights(0.85, 0.5, 8, 34);
  ground(34, 34, P.ground, 0.95);
  box(9, 4.2, 0.25, M("#131a23", { r: 0.95 }), 0, 2.1, -3.3);
  const rug = plane(5.2, 3.4, M("#1b2530", { r: 0.98 }), 0, 0.012, 0.1);
  rug.rotation.x = -Math.PI / 2;
  const sofa = new THREE.Group();
  box(3.0, 0.42, 1.1, M("#2c3a48", { r: 0.92 }), 0, 0.36, 0, sofa);
  box(3.0, 0.72, 0.26, M("#31404f", { r: 0.92 }), 0, 0.72, -0.44, sofa);
  for (const s of [-1, 1]) box(0.26, 0.52, 1.1, M("#31404f", { r: 0.92 }), 1.5 * s, 0.55, 0, sofa);
  sofa.position.set(0, 0, 0.55);
  scene.add(sofa);
  const tv = new THREE.Group();
  box(2.05, 1.22, 0.08, M("#0c1116", { r: 0.4, m: 0.3 }), 0, 1.5, 0, tv);
  const screen = plane(1.9, 1.08, new THREE.MeshStandardMaterial({
    color: 0x0a1218, emissive: new THREE.Color("#6fa8c4"), emissiveIntensity: 0.62, roughness: 0.3
  }), 0, 1.5, 0.05);
  tv.add(screen);
  box(0.9, 0.06, 0.4, M("#131a21", { r: 0.7 }), 0, 0.86, 0, tv);
  box(0.10, 0.42, 0.10, M("#131a21", { r: 0.7 }), 0, 0.64, 0, tv);
  tv.position.set(0, 0, -2.7);
  scene.add(tv);
  const tvLight = new THREE.PointLight(0x9fd8ea, 18, 9, 2);
  tvLight.position.set(0, 1.5, -2.2);
  scene.add(tvLight);
  const viewer = person(P.subject, "#dcbb9a", "#222a34");
  viewer.position.set(0.15, 0, 0.35);
  viewer.rotation.y = Math.PI;
  sit(viewer);
  scene.add(viewer);
  return {
    update(frame) {
      const t = frame / FPS;
      const flick = 0.62 + Math.sin(t * 7.3) * 0.06 + Math.sin(t * 2.1) * 0.04;
      screen.material.emissiveIntensity = flick;
      tvLight.intensity = 26 + (flick - 0.62) * 60;
      viewer.rotation.y = Math.PI + Math.sin(t * 0.6) * 0.05;
      key.intensity = 0.85;
    },
  };
};

ENVS.tilted_store = function () {
  lights(1.35, 0.5, 14, 55);
  ground(60, 60, P.ground, 0.55, 0.25);
  const block = new THREE.Group();
  box(6.4, 5.6, 4.6, M("#20262e", { r: 0.9 }), 0, 2.8, 0, block);
  const glass = plane(4.4, 2.2, new THREE.MeshStandardMaterial({
    color: 0x0a1016, emissive: new THREE.Color("#e8b27a"), emissiveIntensity: 0.45, roughness: 0.4
  }), 0, 1.55, 2.32);
  block.add(glass);
  for (let m = 1; m < 5; m += 1) {
    box(0.06, 2.2, 0.06, M("#141a20", { r: 0.8 }), -2.2 + m * 0.88, 1.55, 2.34, block);
  }
  const sign = plane(4.9, 1.0, new THREE.MeshBasicMaterial({
    map: textTexture("VIDEO", 1024, 200, "#d8a86a", "#12161c", 132)
  }), 0, 4.05, 2.32);
  block.add(sign);
  for (const s of [-1, 1]) box(0.9, 0.7, 0.9, M("#191f26", { r: 0.9 }), 3.6 * s, 0.35, 1.2, block);
  block.position.set(-0.2, 0, 0);
  block.rotation.z = -0.10;
  scene.add(block);
  const papers = [];
  for (let i = 0; i < 22; i += 1) {
    const paper = plane(0.34, 0.46, new THREE.MeshStandardMaterial({
      color: 0xf0e6d2, roughness: 0.95, side: THREE.DoubleSide
    }), 0, 0, 0);
    paper.userData = {
      x: -3.6 + rnd() * 7.2, z: -2.4 + rnd() * 5.0,
      y0: 0.4 + rnd() * 3.4, speed: 0.25 + rnd() * 0.5,
      spin: (rnd() - 0.5) * 1.4, phase: rnd() * 6.28,
    };
    scene.add(paper);
    papers.push(paper);
  }
  // The beat's first clause is "launch its own online service", so the screen sits on the
  // storefront band itself and is in frame for the whole shot.
  const online = plane(2.2, 0.72, new THREE.MeshStandardMaterial({
    color: 0x071014, emissive: new THREE.Color("#6fd0b8"), emissiveIntensity: 0.6, roughness: 0.3
  }), 0, 3.12, 2.34);
  block.add(online);
  const onlineText = plane(1.5, 0.30, new THREE.MeshBasicMaterial({
    map: textTexture("ONLINE", 512, 140, "#07100f", "#7fe0c4", 96)
  }), 0, 3.12, 2.36);
  block.add(onlineText);
  const ev = SHOT.events || {};
  const onFrame = ev.online_frame === undefined ? 0 : ev.online_frame;
  return {
    update(frame) {
      const t = frame / FPS;
      block.rotation.z = -0.10 - 0.012 * smooth(clamp(frame / SHOT.frames, 0, 1));
      for (const p of papers) {
        const d = p.userData;
        const y = (d.y0 + t * d.speed) % 5.0;
        p.position.set(d.x + Math.sin(t * 0.7 + d.phase) * 0.18, 0.06 + y, d.z);
        p.rotation.set(Math.sin(t * 0.5 + d.phase) * 0.5, t * d.spin, Math.cos(t * 0.4 + d.phase) * 0.4);
      }
      online.material.emissiveIntensity = 0.6 + 0.12 * Math.sin(t * 3.1);
    },
  };
};

ENVS.empty_aisle = function () {
  const key = lights(2.4, 0.95, 16, 55);
  ground(50, 50, P.ground, 0.9);
  box(30, 4.4, 0.3, M("#12171d", { r: 0.95 }), 0, 2.2, -13);
  const strips = [];
  const aisleLights = [];
  for (let i = 0; i < 6; i += 1) {
    const s = box(1.4, 0.05, 0.2, new THREE.MeshStandardMaterial({
      color: 0x2a2f36, emissive: new THREE.Color("#dce8f0"), emissiveIntensity: 1.1
    }), 0, 4.3, -2 - i * 2.2);
    strips.push(s);
    const l = new THREE.PointLight(0xdce8f0, 10, 12, 2);
    l.position.set(0, 3.9, -2 - i * 2.2);
    scene.add(l);
    aisleLights.push(l);
  }
  for (const side of [-1, 1]) {
    for (let i = 0; i < 3; i += 1) {
      const w = shelfWall(9.0, 2.6, 0.5, 5);
      w.position.set(2.05 * side, 0, -3.0 - i * 4.2);
      w.rotation.y = side * Math.PI / 2;
    }
  }
  const leaver = person(P.subject, "#d6b396", "#222831");
  leaver.position.set(0.25, 0, -6.0);
  leaver.rotation.y = Math.PI;
  scene.add(leaver);
  const carry = box(0.55, 0.4, 0.42, M("#8a6b4a", { r: 0.9 }), 0.25, 0.95, -6.4);
  const door = plane(3.2, 2.6, new THREE.MeshStandardMaterial({
    color: 0x05080c, emissive: new THREE.Color("#7ea8c4"), emissiveIntensity: 0.5, roughness: 0.5
  }), 0, 1.3, -12.8);
  return {
    update(frame) {
      const t = frame / FPS;
      const p = frame / SHOT.frames;
      leaver.position.z = -5.4 - p * 3.2;
      walk(leaver, t * 4.4, 0.5);
      carry.position.z = leaver.position.z - 0.20;
      carry.position.y = 0.92 + Math.sin(t * 4.4) * 0.012;
      const dim = 1 - 0.72 * smooth(clamp((p - 0.25) / 0.75, 0, 1));
      key.intensity = 2.4 * dim;
      for (const s of strips) s.material.emissiveIntensity = 1.1 * dim;
      for (const l of aisleLights) l.intensity = 10 * dim;
      door.material.emissiveIntensity = 0.5 * (0.4 + 0.6 * p);
    },
  };
};

ENVS.paper_numbers = function () {
  lights(1.5, 0.6, 10, 30);
  ground(30, 30, P.ground, 0.9);
  box(5.4, 0.12, 3.4, M("#2b2620", { r: 0.76 }), 0, 0.06, 0);
  const sheet = plane(3.1, 2.1, new THREE.MeshStandardMaterial({
    map: textTexture("$320 MILLION", 1024, 700, "#20242a", "#f2ead8", 120), roughness: 0.95
  }), 0, 0.13, 0);
  sheet.rotation.x = -Math.PI / 2;
  const caption = plane(3.1, 0.5, new THREE.MeshStandardMaterial({
    map: textTexture("DISH NETWORK · 2011", 1024, 180, "#4a4535", "#f2ead8", 84), roughness: 0.95
  }), 0, 0.135, -1.15);
  caption.rotation.x = -Math.PI / 2;
  const lamp = new THREE.PointLight(0xffe1b0, 22, 9, 2);
  lamp.position.set(0.9, 2.4, 0.6);
  scene.add(lamp);
  return {
    update(frame) {
      const t = frame / FPS;
      const p = frame / SHOT.frames;
      sheet.rotation.z = -0.02 + p * 0.01;
      // A slow light sweep keeps the paper alive; without it the hold reads as a freeze.
      lamp.position.set(0.9 - t * 0.28, 2.4, 0.6 + Math.sin(t * 0.9) * 0.25);
      lamp.intensity = 22 + Math.sin(t * 2.6) * 2.5;
    },
  };
};

ENVS.two_numbers = function () {
  const key = lights(1.6, 0.55, 12, 40);
  ground(60, 60, P.ground, 0.7, 0.15);
  const mSmall = new THREE.MeshStandardMaterial({
    map: textTexture("50", 512, 512, "#cfd6de", "#141a21", 340), roughness: 0.85
  });
  const b1 = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1.5, 1.5), mSmall);
  b1.castShadow = true; b1.receiveShadow = true;
  b1.position.y = 0.75;
  const small = new THREE.Group();
  small.add(b1);
  small.position.set(-2.1, 0, 0);
  small.rotation.y = 0.10;
  scene.add(small);
  const mBig = new THREE.MeshStandardMaterial({
    map: textTexture("320", 512, 512, "#f0d9a0", "#141a21", 250), roughness: 0.85
  });
  const b2 = new THREE.Mesh(new THREE.BoxGeometry(2.1, 5.2, 2.1), mBig);
  b2.castShadow = true; b2.receiveShadow = true;
  b2.position.y = 2.6;
  const big = new THREE.Group();
  big.add(b2);
  big.position.set(1.55, 0, -0.6);
  big.rotation.y = -0.06;
  scene.add(big);
  const upl = new THREE.PointLight(0xffd9a0, 26, 14, 2);
  upl.position.set(1.55, 0.6, 1.6);
  scene.add(upl);
  const rim = new THREE.PointLight(0x86b8d8, 16, 14, 2);
  rim.position.set(-2.1, 1.2, -2.2);
  scene.add(rim);
  return {
    update(frame) {
      const t = frame / FPS;
      big.rotation.y = -0.06 + Math.sin(t * 0.5) * 0.03;
      small.rotation.y = 0.10 + Math.sin(t * 0.7 + 1) * 0.03;
      key.intensity = 1.6;
    },
  };
};
"""

TEMPLATE = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <style>
      html, body { margin: 0; width: __WIDTH__px; height: __HEIGHT__px; overflow: hidden;
                   background: __GROUND__; }
      #root { width: __WIDTH__px; height: __HEIGHT__px; }
      canvas { display: block; }
    </style>
    <script src="./vendor/gsap.min.js"></script>
    <script type="importmap">{ "imports": { "three": "./vendor/three.module.js" } }</script>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0"
         data-duration="__DURATION__" data-width="__WIDTH__" data-height="__HEIGHT__"
         data-fps="__FPS__"></div>
    <script type="module">
      import * as THREE from "three";
__KIT__
__ENVS__
      const framesInShot = SHOT.frames;
      const build = ENVS[SHOT.env];
      if (!build) throw new Error("unknown env: " + SHOT.env);
      const world = build();

      function cameraAt(frame) {
        if (SHOT.camera_path === "orbit") {
          const o = SHOT.orbit;
          const u = smooth(clamp(frame / Math.max(1, framesInShot - 1), 0, 1));
          const ang = o.a0 + (o.a1 - o.a0) * u;
          const r = o.r0 + (o.r1 - o.r0) * u;
          const y = o.y0 + (o.y1 - o.y0) * u;
          camera.position.set(o.center[0] + Math.cos(ang) * r, y, o.center[2] + Math.sin(ang) * r);
          camera.lookAt(o.center[0], o.tgt_y === undefined ? o.center[1] : o.tgt_y, o.center[2]);
          return;
        }
        const k = SHOT.camera;
        // Keys written in episode-global frames (first key past the local range) are
        // rebased to the shot's local 0..frames-1 clock; local keys are untouched.
        const offset = (k.length && k[0].f > framesInShot - 1) ? k[0].f : 0;
        const f = frame + offset;
        let a = k[0], b = k[k.length - 1];
        for (let i = 0; i < k.length - 1; i += 1) {
          if (f >= k[i].f && f <= k[i + 1].f) { a = k[i]; b = k[i + 1]; break; }
        }
        const span = Math.max(1, b.f - a.f);
        const u = smooth(clamp((f - a.f) / span, 0, 1));
        camera.position.set(
          a.pos[0] + (b.pos[0] - a.pos[0]) * u,
          a.pos[1] + (b.pos[1] - a.pos[1]) * u,
          a.pos[2] + (b.pos[2] - a.pos[2]) * u);
        camera.lookAt(
          a.tgt[0] + (b.tgt[0] - a.tgt[0]) * u,
          a.tgt[1] + (b.tgt[1] - a.tgt[1]) * u,
          a.tgt[2] + (b.tgt[2] - a.tgt[2]) * u);
      }

      function renderAt(frame) {
        cameraAt(frame);
        if (world.update) world.update(frame);
        renderer.render(scene, camera);
      }
      const handle = { state: { frame: 0 }, render() { renderAt(Math.round(this.state.frame)); } };
      const tl = gsap.timeline({ paused: true });
      tl.to(handle.state, {
        frame: framesInShot - 1, duration: DUR, ease: "none",
        onUpdate: () => handle.render(),
      }, 0);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
      handle.render();
    </script>
  </body>
</html>
"""


def shot_doc(shot, width, height):
    doc = dict(shot)
    doc.update({
        "width": width,
        "height": height,
        "fps": FPS,
        "frames": shot["end"] - shot["start"],
        "duration": round((shot["end"] - shot["start"]) / FPS, 6),
        "seed": int(shot["shot_id"][1:]) * 7919,
    })
    doc.pop("start", None)
    doc.pop("end", None)
    return doc


def html_for(shot, width, height):
    doc = shot_doc(shot, width, height)
    return (TEMPLATE
            .replace("__KIT__", KIT_JS.replace("/*__SHOT__*/", json.dumps(doc, sort_keys=True)))
            .replace("__ENVS__", ENV_JS)
            .replace("__WIDTH__", str(width))
            .replace("__HEIGHT__", str(height))
            .replace("__FPS__", str(FPS))
            .replace("__DURATION__", f"{doc['duration']:g}")
            .replace("__GROUND__", shot["palette"]["ground"]))


def write_project(shot, run_dir, width, height):
    out = Path(run_dir) / "scenes" / shot["shot_id"]
    (out / "vendor").mkdir(parents=True, exist_ok=True)
    for name in ("three.module.js", "three.core.js", "gsap.min.js"):
        source = VENDOR / name
        if not source.exists():
            raise FileNotFoundError("vendored dependency is missing: " + str(source))
        target = out / "vendor" / name
        if not target.exists():
            target.write_bytes(source.read_bytes())
    (out / "index.html").write_text(html_for(shot, width, height), encoding="utf8")
    (out / "shot.json").write_text(json.dumps(shot_doc(shot, width, height), indent=1), encoding="utf8")
    return out / "index.html"


def build_all(run_dir, width, height):
    return [write_project(shot, run_dir, width, height) for shot in SHOTS]


def render_shot(run_dir, shot, quality, subdir="renders"):
    project_dir = Path(run_dir) / "scenes" / shot["shot_id"]
    output = Path(run_dir) / subdir / f"{shot['shot_id']}.mp4"
    output.parent.mkdir(parents=True, exist_ok=True)
    npx = shutil.which("npx") or shutil.which("npx.cmd") or "npx"
    cmd = [npx, "--yes", HYPERFRAMES, "render", "-f", str(FPS),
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
    width, height = int(args.get("width", 1080)), int(args.get("height", 1920))
    if cmd == "build":
        for path in build_all(run_dir, width, height):
            print(path)
        return 0
    if cmd == "render":
        only = args.get("only")
        for shot in SHOTS:
            if only and shot["shot_id"] not in only.split(","):
                continue
            write_project(shot, run_dir, width, height)
            print(render_shot(run_dir, shot, args.get("quality", "delivery"),
                              args.get("subdir", "renders")))
        return 0
    print("unknown command: " + cmd)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
