// Capital Unmade asset-driven scene runtime. Inlined after KIT_JS, so it shares
// THREE, SHOT, scene, camera, renderer, FPS, DUR, M, plane, textTexture, lights.
// Every frame is a pure function of the frame index: assets are preloaded once,
// then the GSAP timeline registered on window.__timelines["main"] seeks frames.
(async function assetMain() {
  const stats = { assets_loaded: 0, errors: [], ready: false };
  window.__asset_stats = stats;
  try {
    const A = SHOT.asset_scene;
    if (!A) throw new Error("asset_scene missing from SHOT");
    const gltfLoader = new GLTFLoader();
    const hdrLoader = new HDRLoader();
    const gltfCache = new Map();

    function loadGLTF(url) {
      if (!gltfCache.has(url)) gltfCache.set(url, gltfLoader.loadAsync(url));
      return gltfCache.get(url);
    }

    // ---- preload every asset before any frame is captured -----------------------
    const urls = new Set();
    for (const p of A.props || []) urls.add(p.url);
    for (const c of A.characters || []) {
      urls.add(c.url);
      for (const s of c.clips || []) urls.add(s.url);
    }
    const gltfJobs = [...urls].map((u) => loadGLTF(u).then((g) => { stats.assets_loaded += 1; return g; }));

    // ---- preload shell material textures ------------------------------------------
    const textureLoader = new THREE.TextureLoader();
    const textures = new Map();
    const textureUrls = new Set();
    for (const s of A.shell || []) {
      const t = s.material && s.material.textures;
      if (!t) continue;
      for (const k of ["map", "normal_map", "roughness_map", "metalness_map"]) {
        if (t[k]) textureUrls.add(t[k]);
      }
    }
    const textureJobs = [...textureUrls].map((u) => textureLoader.loadAsync(u).then((tex) => {
      textures.set(u, tex);
      stats.assets_loaded += 1;
      return tex;
    }).catch(() => {
      throw new Error("material texture failed to load: " + u + " (missing or unreadable in assets/)");
    }));
    const jobs = [...gltfJobs, ...textureJobs];
    let hdriJob = null;
    if (A.hdri) {
      hdriJob = hdrLoader.loadAsync(A.hdri).then((t) => { stats.assets_loaded += 1; return t; });
      jobs.push(hdriJob);
    }
    await Promise.all(jobs);
    let hdriTex = null;
    if (A.hdri) {
      hdriTex = await hdriJob;
      const pmrem = new THREE.PMREMGenerator(renderer);
      pmrem.compileEquirectangularShader();
      const env = pmrem.fromEquirectangular(hdriTex);
      scene.environment = env.texture;
      scene.environmentIntensity = A.hdri_intensity === undefined ? 0.75 : A.hdri_intensity;
      hdriTex.dispose();
      pmrem.dispose();
    }

    // ---- global look --------------------------------------------------------------
    if (A.background) scene.background = new THREE.Color(A.background);
    if (A.fog) scene.fog = new THREE.Fog(new THREE.Color(A.fog.color), A.fog.near, A.fog.far);
    if (A.exposure !== undefined) renderer.toneMappingExposure = A.exposure;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFShadowMap;

    function shellTexture(url, colorSpace, repeat) {
      const base = textures.get(url);
      if (!base) throw new Error("material texture was not preloaded: " + url);
      const tex = base.clone();
      tex.colorSpace = colorSpace;
      if (repeat) {
        tex.wrapS = THREE.RepeatWrapping;
        tex.wrapT = THREE.RepeatWrapping;
        tex.repeat.set(repeat[0], repeat[1]);
      }
      tex.needsUpdate = true;
      return tex;
    }

    function materialFromSpec(m) {
      const mat = new THREE.MeshStandardMaterial({
        color: new THREE.Color(m.color || "#808080"),
        roughness: m.roughness === undefined ? 0.85 : m.roughness,
        metalness: m.metalness === undefined ? 0.04 : m.metalness,
      });
      const t = m.textures;
      if (t) {
        const rep = Array.isArray(m.repeat) ? m.repeat : null;
        if (t.map) mat.map = shellTexture(t.map, THREE.SRGBColorSpace, rep);
        if (t.normal_map) {
          mat.normalMap = shellTexture(t.normal_map, THREE.NoColorSpace, rep);
          const ns = m.normal_scale === undefined ? 1 : m.normal_scale;
          mat.normalScale = new THREE.Vector2(ns, ns);
        }
        if (t.roughness_map) mat.roughnessMap = shellTexture(t.roughness_map, THREE.NoColorSpace, rep);
        if (t.metalness_map) mat.metalnessMap = shellTexture(t.metalness_map, THREE.NoColorSpace, rep);
      }
      if (m.emissive) {
        mat.emissive = new THREE.Color(m.emissive);
        mat.emissiveIntensity = m.emissive_intensity === undefined ? 1 : m.emissive_intensity;
      }
      if (m.opacity !== undefined && m.opacity < 1) { mat.transparent = true; mat.opacity = m.opacity; }
      if (m.side === "double") mat.side = THREE.DoubleSide;
      return mat;
    }

    function makeLabel(spec) {
      const c = document.createElement("canvas");
      const res = spec.res || [1024, 320];
      c.width = res[0]; c.height = res[1];
      const g = c.getContext("2d");
      if (spec.bg && spec.bg !== "transparent") { g.fillStyle = spec.bg; g.fillRect(0, 0, c.width, c.height); }
      g.fillStyle = spec.fg || "#f2e8d5";
      g.font = "bold " + (spec.font_px || 120) + 'px "Segoe UI", Arial, sans-serif';
      g.textAlign = "center"; g.textBaseline = "middle";
      const lines = String(spec.text).split("\n");
      const lh = c.height / (lines.length + 0.5);
      lines.forEach((ln, i) => g.fillText(ln, c.width / 2, lh * (i + 0.75)));
      const tex = new THREE.CanvasTexture(c);
      tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
      const mat = new THREE.MeshStandardMaterial({
        map: tex, roughness: 0.92, metalness: 0.0,
        transparent: spec.bg === "transparent" || !!spec.transparent,
      });
      if (spec.emissive) { mat.emissive = new THREE.Color("#ffffff"); mat.emissiveMap = tex; mat.emissiveIntensity = spec.emissive_intensity || 0.35; }
      const mesh = new THREE.Mesh(new THREE.PlaneGeometry(spec.size[0], spec.size[1]), mat);
      mesh.position.set(...(spec.pos || [0, 1.5, 0]));
      const r = spec.rot || [0, 0, 0];
      mesh.rotation.set(r[0] * Math.PI / 180, r[1] * Math.PI / 180, r[2] * Math.PI / 180);
      mesh.receiveShadow = false;
      scene.add(mesh);
      return mesh;
    }

    // ---- environment shell -------------------------------------------------------
    for (const s of A.shell || []) {
      const mat = materialFromSpec(s.material || {});
      const geo = new THREE.BoxGeometry(s.size[0], s.size[1], s.size[2]);
      const mesh = new THREE.Mesh(geo, mat);
      mesh.position.set(...(s.pos || [0, 0, 0]));
      const r = s.rot || [0, 0, 0];
      mesh.rotation.set(r[0] * Math.PI / 180, r[1] * Math.PI / 180, r[2] * Math.PI / 180);
      mesh.receiveShadow = true;
      mesh.castShadow = !!s.cast_shadow;
      scene.add(mesh);
    }
    for (const lab of A.labels || []) makeLabel(lab);

    // ---- lights ------------------------------------------------------------------
    const lightRigs = [];
    for (const L of A.lights || []) {
      let light;
      if (L.type === "hemisphere") {
        light = new THREE.HemisphereLight(new THREE.Color(L.sky || "#dce8ff"), new THREE.Color(L.ground || "#1a1c22"), L.intensity);
      } else if (L.type === "ambient") {
        light = new THREE.AmbientLight(new THREE.Color(L.color || "#ffffff"), L.intensity);
      } else if (L.type === "point") {
        light = new THREE.PointLight(new THREE.Color(L.color || "#ffffff"), L.intensity, L.distance || 0, L.decay === undefined ? 2 : L.decay);
        light.position.set(...L.pos);
      } else {
        light = new THREE.DirectionalLight(new THREE.Color(L.color || "#ffffff"), L.intensity);
        light.position.set(...(L.pos || [0, 8, 4]));
        if (L.target) light.target.position.set(...L.target);
        scene.add(light.target);
        if (L.cast_shadow) {
          light.castShadow = true;
          const size = L.shadow_size || 2048;
          light.shadow.mapSize.set(size, size);
          const ext = L.shadow_extent || 10;
          light.shadow.camera.left = -ext; light.shadow.camera.right = ext;
          light.shadow.camera.top = ext; light.shadow.camera.bottom = -ext;
          light.shadow.camera.near = 0.1; light.shadow.camera.far = L.shadow_far || 50;
          light.shadow.bias = L.shadow_bias === undefined ? -0.0006 : L.shadow_bias;
          light.shadow.normalBias = 0.02;
        }
      }
      scene.add(light);
      lightRigs.push({ light, base: L.intensity, pulse: L.pulse || null });
    }

    function prepObject(obj, opts) {
      obj.traverse((n) => {
        if (!n.isMesh) return;
        n.castShadow = opts.castShadow !== false;
        n.receiveShadow = true;
        if (n.isSkinnedMesh) n.frustumCulled = false;
        const mats = Array.isArray(n.material) ? n.material : [n.material];
        for (const mat of mats) {
          if (!mat) continue;
          if (mat.map) mat.map.anisotropy = 4;
          if (mat.envMapIntensity !== undefined) mat.envMapIntensity = opts.envIntensity === undefined ? 0.9 : opts.envIntensity;
          if (opts.recolor && mat.color) mat.color.multiply(new THREE.Color(opts.recolor));
        }
      });
    }

    function normalizeProp(obj, spec) {
      obj.updateMatrixWorld(true);
      let box = new THREE.Box3().setFromObject(obj);
      const size = box.getSize(new THREE.Vector3());
      let s = spec.scale === undefined ? 1 : spec.scale;
      if (spec.fit_height) s = spec.fit_height / Math.max(1e-4, size.y);
      else if (spec.fit_width) s = spec.fit_width / Math.max(1e-4, size.x);
      else if (spec.fit_depth) s = spec.fit_depth / Math.max(1e-4, size.z);
      obj.scale.multiplyScalar(s);
      obj.updateMatrixWorld(true);
      box = new THREE.Box3().setFromObject(obj);
      const anchor = spec.anchor || "bottom";
      if (anchor === "bottom") {
        const c = box.getCenter(new THREE.Vector3());
        obj.position.x -= c.x; obj.position.z -= c.z; obj.position.y -= box.min.y;
      } else if (anchor === "center") {
        obj.position.sub(box.getCenter(new THREE.Vector3()));
      }
      if (spec.y_offset) obj.position.y += spec.y_offset;
    }

    const propNodes = new Map();
    const props = [];
    for (const p of A.props || []) {
      const g = await loadGLTF(p.url);
      const wrapper = new THREE.Group();
      const obj = g.scene.clone(true);
      prepObject(obj, { recolor: p.recolor, envIntensity: p.env_intensity });
      normalizeProp(obj, p);
      wrapper.add(obj);
      wrapper.position.set(...(p.pos || [0, 0, 0]));
      const r = p.rot || [0, 0, 0];
      wrapper.rotation.set(r[0] * Math.PI / 180, r[1] * Math.PI / 180, r[2] * Math.PI / 180);
      if (p.visible === false) wrapper.visible = false;
      scene.add(wrapper);
      const rec = { id: p.id, wrapper, obj, basePos: wrapper.position.clone(), baseRot: wrapper.rotation.clone(), motion: p.motion || null, spec: p };
      props.push(rec);
      if (p.id) propNodes.set(p.id, rec);
    }

    // ---- characters ---------------------------------------------------------------
    function inPlaceClip(clip) {
      const out = clip.clone();
      for (const track of out.tracks) {
        if (track.name.includes("Pelvis") && track.name.endsWith(".position")) {
          const v = track.values, n = v.length / 3;
          if (n > 1) {
            for (let c = 0; c < 3; c += 1) {
              const delta = v[(n - 1) * 3 + c] - v[c];
              for (let i = 0; i < n; i += 1) v[i * 3 + c] -= delta * (i / (n - 1));
            }
          }
        }
      }
      return out;
    }

    const charNodes = new Map();
    const characters = [];
    for (const c of A.characters || []) {
      const g = await loadGLTF(c.url);
      const obj = skeletonClone(g.scene);
      prepObject(obj, { envIntensity: c.env_intensity, recolor: c.recolor });
      obj.updateMatrixWorld(true);
      const bbox = new THREE.Box3().setFromObject(obj);
      if (c.ground !== false) obj.position.y -= bbox.min.y;
      const group = new THREE.Group();
      group.add(obj);
      group.position.set(...(c.pos || [0, 0, 0]));
      const r = c.rot || [0, 0, 0];
      group.rotation.set(r[0] * Math.PI / 180, r[1] * Math.PI / 180, r[2] * Math.PI / 180);
      const sc = c.scale === undefined ? 1 : c.scale;
      group.scale.setScalar(sc);
      if (c.visible === false) group.visible = false;
      scene.add(group);
      const mixer = new THREE.AnimationMixer(obj);
      const actions = new Map();
      for (const sched of c.clips || []) {
        const cg = await loadGLTF(sched.url);
        let clip = cg.animations[0];
        if (!clip) throw new Error("no animation in " + sched.url);
        if (sched.in_place) clip = inPlaceClip(clip);
        actions.set(sched.clip, { action: mixer.clipAction(clip), clip, sched });
      }
      const headBone = obj.getObjectByName("Bip01 Head") || obj.getObjectByName("Bip01_Head") || null;
      const rec = {
        id: c.id, group, obj, mixer, actions, headBone,
        basePos: group.position.clone(), baseRot: group.rotation.clone(),
        clips: (c.clips || []).slice().sort((a, b) => (a.start || 0) - (b.start || 0)),
        move: c.move || null, lookAt: c.look_at || null, spec: c,
      };
      characters.push(rec);
      if (c.id) charNodes.set(c.id, rec);
    }

    function resolvePoint(target) {
      if (Array.isArray(target)) return new THREE.Vector3(...target);
      if (typeof target === "string") {
        if (propNodes.has(target)) return propNodes.get(target).wrapper.getWorldPosition(new THREE.Vector3());
        if (charNodes.has(target)) return charNodes.get(target).group.getWorldPosition(new THREE.Vector3()).add(new THREE.Vector3(0, 1.5, 0));
      }
      return null;
    }

    function applyCharacter(rec, frame) {
      const t = frame / FPS;
      if (rec.move) {
        const m = rec.move;
        const s = (m.start || 0), e = m.end === undefined ? SHOT.frames - 1 : m.end;
        let u = Math.min(1, Math.max(0, (frame - s) / Math.max(1, e - s)));
        if (m.ease === "smooth") u = u * u * (3 - 2 * u);
        const from = m.from, to = m.to;
        rec.group.position.set(
          from[0] + (to[0] - from[0]) * u,
          from[1] + (to[1] - from[1]) * u,
          from[2] + (to[2] - from[2]) * u);
        if (m.face_move) {
          const dx = to[0] - from[0], dz = to[2] - from[2];
          if (Math.abs(dx) + Math.abs(dz) > 1e-4) rec.group.rotation.y = Math.atan2(dx, dz);
        }
      }
      let active = null;
      for (const s of rec.clips) {
        if ((s.start || 0) <= frame) active = s;
      }
      rec.mixer.stopAllAction();
      if (active) {
        const entry = rec.actions.get(active.clip);
        if (entry) {
          const act = entry.action;
          const clip = entry.clip;
          const dur = Math.max(1e-4, clip.duration);
          const speed = active.speed === undefined ? 1 : active.speed;
          let local = (t - ((active.start || 0) / FPS)) * speed;
          if (active.loop === false) local = Math.min(dur, Math.max(0, local));
          else local = ((local % dur) + dur) % dur;
          act.reset();
          act.setLoop(active.loop === false ? THREE.LoopOnce : THREE.LoopRepeat, active.loop === false ? 1 : Infinity);
          act.clampWhenFinished = active.loop === false;
          act.play();
          act.time = local;
          rec.mixer.update(0);
        }
      }
      if (rec.lookAt && rec.headBone) {
        const target = resolvePoint(rec.lookAt.target);
        if (target) {
          rec.group.updateMatrixWorld(true);
          const bone = rec.headBone;
          const parent = bone.parent;
          if (parent) {
            const boneW = bone.getWorldPosition(new THREE.Vector3());
            const qParentInv = parent.getWorldQuaternion(new THREE.Quaternion()).invert();
            const qOldWorld = bone.getWorldQuaternion(new THREE.Quaternion());
            const eyeR = rec.obj.getObjectByName("Bip01 REye") || rec.obj.getObjectByName("Bip01_REye");
            const eyeL = rec.obj.getObjectByName("Bip01 LEye") || rec.obj.getObjectByName("Bip01_LEye");
            let forwardAxis = new THREE.Vector3(0, 0, 1);
            if (eyeR && eyeL) {
              const rp = eyeR.getWorldPosition(new THREE.Vector3());
              const lp = eyeL.getWorldPosition(new THREE.Vector3());
              const eyeMid = rp.clone().add(lp).multiplyScalar(0.5);
              const fwd = eyeMid.sub(boneW); fwd.y = 0;
              if (fwd.lengthSq() > 1e-6) {
                forwardAxis = fwd.normalize().applyQuaternion(qOldWorld.clone().invert());
              }
            }
            const curDir = forwardAxis.clone().applyQuaternion(qOldWorld).normalize();
            const wantDir = target.clone().sub(boneW).normalize();
            const full = new THREE.Quaternion().setFromUnitVectors(curDir, wantDir);
            const weight = rec.lookAt.weight === undefined ? 0.5 : rec.lookAt.weight;
            const identity = new THREE.Quaternion();
            const clamped = identity.clone().slerp(full, Math.min(1, weight));
            const qNewWorld = clamped.multiply(qOldWorld);
            bone.quaternion.copy(qParentInv.multiply(qNewWorld));
            bone.updateMatrixWorld(true);
          }
        }
      }
    }

    function applyProp(rec, frame) {
      const m = rec.motion;
      if (!m) return;
      const t = frame / FPS;
      if (m.type === "spin") {
        const axis = m.axis || "y";
        const angle = (m.phase || 0) + t * (m.speed === undefined ? 1 : m.speed);
        rec.wrapper.rotation.set(rec.baseRot.x, rec.baseRot.y, rec.baseRot.z);
        rec.wrapper.rotation[axis] += angle;
      } else if (m.type === "slide") {
        const s = m.start || 0, e = m.end === undefined ? SHOT.frames - 1 : m.end;
        let u = Math.min(1, Math.max(0, (frame - s) / Math.max(1, e - s)));
        if (m.ease === "smooth") u = u * u * (3 - 2 * u);
        const from = m.from || [0, 0, 0], to = m.to || [0, 0, 0];
        rec.wrapper.position.set(
          rec.basePos.x + from[0] + (to[0] - from[0]) * u,
          rec.basePos.y + from[1] + (to[1] - from[1]) * u,
          rec.basePos.z + from[2] + (to[2] - from[2]) * u);
      } else if (m.type === "bob") {
        const amp = m.amp === undefined ? 0.05 : m.amp;
        const freq = m.freq === undefined ? 1 : m.freq;
        const axis = m.axis || "y";
        rec.wrapper.position.copy(rec.basePos);
        rec.wrapper.position[axis] += Math.sin(t * Math.PI * 2 * freq + (m.phase || 0)) * amp;
      } else if (m.type === "scale_in") {
        const s = m.start || 0, e = m.end === undefined ? SHOT.frames - 1 : m.end;
        const u = Math.min(1, Math.max(0, (frame - s) / Math.max(1, e - s)));
        rec.wrapper.scale.setScalar((m.from === undefined ? 0.01 : m.from) + ((m.to === undefined ? 1 : m.to) - (m.from === undefined ? 0.01 : m.from)) * u);
      }
    }

    function applyLights(frame) {
      const t = frame / FPS;
      for (const rig of lightRigs) {
        if (rig.pulse) {
          const p = rig.pulse;
          rig.light.intensity = rig.base * (1 + Math.sin(t * Math.PI * 2 * (p.freq || 1) * 0.5 + (p.phase || 0)) * (p.amount || 0.1));
        }
      }
    }

    const framesInShot = SHOT.frames;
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
      for (const p of props) applyProp(p, frame);
      for (const c of characters) applyCharacter(c, frame);
      applyLights(frame);
      renderer.render(scene, camera);
    }

    renderAt(0);
    renderer.compile(scene, camera);
    window.__asset_debug = { props, characters, scene, camera, renderer, renderAt, THREE };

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
    stats.ready = true;
  } catch (err) {
    stats.errors.push(String(err && err.stack || err));
    console.error("asset scene failed:", err);
    window.__hfStartupError = String(err && err.message || err);
    const box = document.createElement("pre");
    box.style.cssText = "position:fixed;inset:0;color:#fff;background:#300;padding:24px;font:16px monospace;z-index:99;white-space:pre-wrap";
    box.textContent = "ASSET SCENE ERROR\n" + (err && err.stack || err);
    document.body.appendChild(box);
  }
})();
