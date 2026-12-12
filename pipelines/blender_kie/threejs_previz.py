"""Three.js + HyperFrames previz backend (P2-6).

Writes a self-contained HyperFrames project for one IR shot: the scene graph is inlined,
`three` and `gsap` are vendored from the pinned spike install, and every frame is a pure
function of its time. Rendering is done by the `hyperframes` CLI; nothing here touches the
network.
"""

import json
import shutil
from pathlib import Path

import long_pipeline as core
import scene_builder

HERE = Path(__file__).resolve().parent
VENDOR = HERE / "spikes" / "threejs-previz" / "vendor"
HYPERFRAMES = "hyperframes@0.10.36"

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
      const SHOT = __SCENE__;
      const WIDTH = __WIDTH__, HEIGHT = __HEIGHT__;
      const FPS = SHOT.fps, DURATION = SHOT.frames / FPS;
      const toThree = (p) => [p[0], p[2], -p[1]];

      const renderer = new THREE.WebGLRenderer({ antialias: true });
      renderer.setPixelRatio(1);
      renderer.setSize(WIDTH, HEIGHT);
      document.getElementById("root").appendChild(renderer.domElement);

      const scene = new THREE.Scene();
      const ground = SHOT.environment.palette.ground;
      scene.background = new THREE.Color(ground);
      scene.fog = new THREE.Fog(new THREE.Color(ground), 14, 34);
      scene.add(new THREE.HemisphereLight(0xffffff, 0x30343c, 1.1));
      const key = new THREE.DirectionalLight(0xfff2dc, 2.2);
      key.position.set(-4, 7, 6);
      scene.add(key);

      const floor = new THREE.Mesh(
        new THREE.PlaneGeometry(60, 60),
        new THREE.MeshStandardMaterial({ color: new THREE.Color(ground), roughness: 0.95 })
      );
      floor.rotation.x = -Math.PI / 2;
      scene.add(floor);

      const meshes = {};
      const base = {};
      const geometryFor = (shape) => {
        if (shape === "sphere") return new THREE.SphereGeometry(1, 24, 16);
        if (shape === "cylinder") return new THREE.CylinderGeometry(1, 1, 1, 24);
        return new THREE.BoxGeometry(1, 1, 1);
      };
      for (const item of SHOT.objects) {
        const material = new THREE.MeshStandardMaterial({
          color: new THREE.Color(item.palette), roughness: 0.7,
        });
        const mesh = new THREE.Mesh(geometryFor(item.shape), material);
        const p = toThree(item.position);
        mesh.position.set(p[0], p[1], p[2]);
        // Three's unit cylinder is height 1; Blender's depth is a full height, so double it.
        const height = item.shape === "cylinder" ? item.scale[2] * 2 : item.scale[2];
        mesh.scale.set(item.scale[0], height, item.scale[1]);
        scene.add(mesh);
        meshes[item.id] = mesh;
        base[item.id] = { p: mesh.position.clone(), r: 0 };
      }

      const ownerMesh = (name) => {
        let fallback = null;
        for (const item of SHOT.objects) {
          if (item.owner !== name) continue;
          const mesh = meshes[item.id];
          if (!mesh) continue;
          if (item.shape === "sphere") return mesh;
          if (!fallback) fallback = mesh;
        }
        return fallback;
      };
      // Read after applyActions so the target follows the animated mesh at the same t.
      const ownerPoint = (name) => {
        const mesh = ownerMesh(name);
        return mesh
          ? [mesh.position.x, mesh.position.y, mesh.position.z]
          : [0, 1, 0];
      };
      // Circular orbit in the XZ plane, shortest way round, exact endpoints.
      const orbitPoint = (pa, pb, center, u) => {
        const angA = Math.atan2(pa[2] - center[2], pa[0] - center[0]);
        const angB = Math.atan2(pb[2] - center[2], pb[0] - center[0]);
        let sweep = angB - angA;
        while (sweep > Math.PI) sweep -= 2 * Math.PI;
        while (sweep < -Math.PI) sweep += 2 * Math.PI;
        const radiusA = Math.hypot(pa[0] - center[0], pa[2] - center[2]);
        const radiusB = Math.hypot(pb[0] - center[0], pb[2] - center[2]);
        const radius = radiusA + (radiusB - radiusA) * u;
        const angle = angA + sweep * u;
        return [
          center[0] + Math.cos(angle) * radius,
          pa[1] + (pb[1] - pa[1]) * u,
          center[2] + Math.sin(angle) * radius,
        ];
      };

      const camera = new THREE.PerspectiveCamera(45, WIDTH / HEIGHT, 0.1, 100);
      const kfs = [...SHOT.camera.keyframes].sort((a, b) => a.frame - b.frame);
      function cameraAt(t) {
        const frame = t * FPS;
        if (!kfs.length) { camera.position.set(3, 1.7, 6); camera.lookAt(0, 1, 0); return; }
        let a = kfs[0], b = kfs[kfs.length - 1];
        for (let i = 0; i < kfs.length - 1; i += 1) {
          if (frame >= kfs[i].frame && frame <= kfs[i + 1].frame) { a = kfs[i]; b = kfs[i + 1]; break; }
        }
        const span = Math.max(1, b.frame - a.frame);
        const u = Math.min(1, Math.max(0, (frame - a.frame) / span));
        const pa = toThree(a.position), pb = toThree(b.position);
        const targetA = ownerPoint(a.target || b.target || "");
        const targetB = ownerPoint(b.target || a.target || "");
        const target = [
          targetA[0] + (targetB[0] - targetA[0]) * u,
          targetA[1] + (targetB[1] - targetA[1]) * u,
          targetA[2] + (targetB[2] - targetA[2]) * u,
        ];
        if (SHOT.camera.path === "orbit") {
          const p = orbitPoint(pa, pb, target, u);
          camera.position.set(p[0], p[1], p[2]);
        } else {
          camera.position.set(
            pa[0] + (pb[0] - pa[0]) * u,
            pa[1] + (pb[1] - pa[1]) * u,
            pa[2] + (pb[2] - pa[2]) * u
          );
        }
        camera.lookAt(target[0], target[1], target[2]);
      }

      function applyActions(t) {
        const posDelta = {}, rotDelta = {};
        for (const id of Object.keys(meshes)) {
          posDelta[id] = [0, 0, 0];
          rotDelta[id] = 0;
        }
        for (const action of SHOT.actions) {
          const entries = Object.keys(meshes).filter(
            (id) => id.startsWith(action.object + ":") || id === action.object);
          if (!entries.length) continue;
          const start = action.start / FPS, end = action.end / FPS;
          const span = Math.max(1e-6, end - start);
          const u = Math.min(1, Math.max(0, (t - start) / span));
          const d = toThree(action.delta);
          for (const id of entries) {
            if (action.channel === "rotation") {
              rotDelta[id] += action.delta[2] * u;
            } else if (action.channel === "position") {
              posDelta[id][0] += d[0] * u;
              posDelta[id][1] += d[1] * u;
              posDelta[id][2] += d[2] * u;
            }
          }
        }
        for (const id of Object.keys(meshes)) {
          meshes[id].position.set(
            base[id].p.x + posDelta[id][0],
            base[id].p.y + posDelta[id][1],
            base[id].p.z + posDelta[id][2]);
          meshes[id].rotation.set(0, base[id].r + rotDelta[id], 0);
        }
      }

      function renderAt(t) {
        applyActions(t);
        cameraAt(t);
        renderer.render(scene, camera);
      }
      const handle = { state: { progress: 0 },
                       render() { renderAt(this.state.progress * DURATION); } };
      window.__hfThreeRender_main = handle;
      const tl = gsap.timeline({ paused: true });
      tl.to(handle.state, {
        progress: 1, duration: DURATION, ease: "none", onUpdate: () => handle.render(),
      }, 0);
      window.__timelines["main"] = tl;
      tl.seek(0);
      handle.render();
    </script>
  </body>
</html>
"""


def html_for(scene):
    return (TEMPLATE
            .replace("__SCENE__", json.dumps(scene, sort_keys=True))
            .replace("__WIDTH__", str(core.WIDTH))
            .replace("__HEIGHT__", str(core.HEIGHT))
            .replace("__FPS__", str(scene["fps"]))
            .replace("__DURATION__", f"{scene['frames'] / scene['fps']:g}")
            .replace("__GROUND__", scene["environment"]["palette"]["ground"]))


def write_project(scene, out_dir):
    out = Path(out_dir)
    (out / "vendor").mkdir(parents=True, exist_ok=True)
    for name in ("three.module.js", "three.core.js", "gsap.min.js"):
        source = VENDOR / name
        if not source.exists():
            raise FileNotFoundError("vendored dependency is missing: " + str(source))
        target = out / "vendor" / name
        if source.resolve() != target.resolve():
            shutil.copyfile(source, target)
    (out / "index.html").write_text(html_for(scene), encoding="utf8")
    return out / "index.html"


def render_command(out_dir, output, fps=24):
    return ["npx", "--yes", HYPERFRAMES, "render", "-f", str(fps),
            "-o", str(output), str(out_dir)]
