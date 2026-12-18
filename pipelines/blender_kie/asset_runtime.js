// Capital Unmade asset-driven scene runtime. Inlined after KIT_JS, so it shares
// THREE, SHOT, scene, camera, renderer, FPS, DUR, M, plane, textTexture, lights.
// Every frame is a pure function of the frame index: assets are preloaded once,
// then the GSAP timeline registered on window.__timelines["main"] seeks frames.
function smooth01(u) {
  const c = Math.min(1, Math.max(0, u));
  return c * c * (3 - 2 * c);
}

function twoLinkAngles(distance, l1, l2) {
  // Law of cosines; reach is clamped inside the sum of the two link lengths.
  const d = Math.min(Math.max(distance, Math.abs(l1 - l2) + 1e-4), l1 + l2 - 1e-4);
  const cosHip = Math.min(1, Math.max(-1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)));
  const cosKnee = Math.min(1, Math.max(-1, (l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2)));
  return { distance: d, hip: Math.acos(cosHip), knee: Math.acos(cosKnee) };
}

function motionSample(schedules, blendFrames, frame, fps) {
  const rawBlend = blendFrames === undefined || blendFrames === null ? 6 : blendFrames;
  const blend = Math.max(0, Math.min(12, rawBlend));
  const active = [];
  schedules.forEach((sched, index) => {
    const start = sched.start || 0;
    if (start > frame) return;
    const speed = sched.speed === undefined ? 1 : sched.speed;
    const duration = Math.max(1e-4, sched.duration);
    const durFrames = duration * fps / speed;
    if (sched.loop === false && frame > start + durFrames) return;
    active.push({ index, sched, start, speed, duration });
  });
  if (!active.length) return [];
  let newest = active[0];
  for (const item of active) {
    if (item.start >= newest.start) newest = item;
  }
  const weights = new Map();
  if (active.length === 1) {
    weights.set(active[0].index, 1);
  } else {
    const ramped = blend > 0 ? smooth01((frame - newest.start) / Math.max(1, blend)) : 1;
    weights.set(newest.index, ramped);
    const older = active.filter((item) => item !== newest);
    const share = older.length ? (1 - ramped) / older.length : 0;
    for (const item of older) weights.set(item.index, share);
  }
  return active.map((item) => {
    let local = (frame / fps - item.start / fps) * item.speed;
    if (item.sched.loop === false) {
      local = Math.min(item.duration, Math.max(0, local));
    } else {
      local = ((local % item.duration) + item.duration) % item.duration;
    }
    return { index: item.index, local, weight: weights.get(item.index) || 0 };
  });
}

function boundedCorrection(anchor, current, limit) {
  const max = limit === undefined ? 0.03 : limit;
  const delta = [
    anchor[0] - current[0],
    anchor[1] - current[1],
    anchor[2] - current[2],
  ];
  const distance = Math.hypot(delta[0], delta[1], delta[2]);
  const scale = distance > max ? max / distance : 1;
  const correction = [delta[0] * scale, delta[1] * scale, delta[2] * scale];
  const position = [
    current[0] + correction[0],
    current[1] + correction[1],
    current[2] + correction[2],
  ];
  const residual = Math.hypot(anchor[0] - position[0], anchor[1] - position[1],
    anchor[2] - position[2]);
  return { correction, position, reachable: distance <= max + 1e-9, residual };
}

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
      const rec = { id: p.id, wrapper, obj, basePos: wrapper.position.clone(),
        baseRot: wrapper.rotation.clone(), baseQuat: wrapper.quaternion.clone(),
        motion: p.motion || null, spec: p };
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
      const clipEntries = [];
      for (const sched of c.clips || []) {
        const cg = await loadGLTF(sched.url);
        if (!cg.animations[0]) throw new Error("no animation in " + sched.url);
        let clip = cg.animations[0].clone();
        if (sched.in_place) clip = inPlaceClip(clip);
        const action = mixer.clipAction(clip);
        const entry = { action, clip, sched };
        clipEntries.push(entry);
        actions.set(sched.clip, entry);
      }
      const headBone = obj.getObjectByName("Bip01 Head") || obj.getObjectByName("Bip01_Head") || null;
      const baseBoneTransforms = new Map();
      const contactBones = new Map();
      const rememberBone = (bone) => {
        if (bone && !baseBoneTransforms.has(bone)) {
          baseBoneTransforms.set(bone, {
            position: bone.position.clone(),
            quaternion: bone.quaternion.clone(),
            scale: bone.scale.clone(),
          });
        }
      };
      obj.traverse((node) => { if (node.isBone) rememberBone(node); });
      rememberBone(headBone);
      for (const contact of c.contacts || []) {
        const bone = obj.getObjectByName(contact.bone);
        if (bone) {
          contactBones.set(contact.bone, bone);
          rememberBone(bone);
        }
      }
      const rec = {
        id: c.id, group, obj, mixer, actions, clipEntries, headBone,
        baseBoneTransforms, contactBones, errors: [],
        basePos: group.position.clone(), baseRot: group.rotation.clone(),
        clips: (c.clips || []).slice().sort((a, b) => (a.start || 0) - (b.start || 0)),
        contacts: c.contacts || [], schedule: c.schedule || null,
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

    function applyWorldRotation(bone, targetWorldQuat) {
      const parentQ = bone.parent
        ? bone.parent.getWorldQuaternion(new THREE.Quaternion())
        : new THREE.Quaternion();
      bone.quaternion.copy(parentQ.invert().multiply(targetWorldQuat));
      bone.updateMatrixWorld(true);
    }

    function solveLimb(upper, lower, end, target, pole) {
      upper.updateMatrixWorld(true);
      const upperPos = upper.getWorldPosition(new THREE.Vector3());
      const lowerPos = lower.getWorldPosition(new THREE.Vector3());
      const endPos = end.getWorldPosition(new THREE.Vector3());
      const l1 = upperPos.distanceTo(lowerPos);
      const l2 = lowerPos.distanceTo(endPos);
      if (l1 < 1e-4 || l2 < 1e-4) return { reachable: false, reason: "degenerate limb" };
      const rawDistance = target.distanceTo(upperPos);
      const angles = twoLinkAngles(rawDistance, l1, l2);
      const reachable = rawDistance <= l1 + l2 + 1e-6;
      const axis = target.clone().sub(upperPos).normalize();
      const poleVec = pole.clone();
      poleVec.sub(axis.clone().multiplyScalar(poleVec.dot(axis)));
      if (poleVec.lengthSq() < 1e-8) {
        poleVec.set(0, 0, 1);
        poleVec.sub(axis.clone().multiplyScalar(poleVec.dot(axis)));
      }
      if (poleVec.lengthSq() < 1e-8) poleVec.set(1, 0, 0);
      poleVec.normalize();
      const joint = upperPos.clone()
        .add(axis.clone().multiplyScalar(l1 * Math.cos(angles.hip)))
        .add(poleVec.clone().multiplyScalar(l1 * Math.sin(angles.hip)));
      const upperWorldQ = upper.getWorldQuaternion(new THREE.Quaternion());
      const desiredUpper = joint.clone().sub(upperPos).normalize();
      const currentLower = lowerPos.clone().sub(upperPos).normalize();
      const qUpperWorld = new THREE.Quaternion()
        .setFromUnitVectors(currentLower, desiredUpper).multiply(upperWorldQ);
      applyWorldRotation(upper, qUpperWorld);
      const newLower = lower.getWorldPosition(new THREE.Vector3());
      const newEnd = end.getWorldPosition(new THREE.Vector3());
      const lowerWorldQ = lower.getWorldQuaternion(new THREE.Quaternion());
      const desiredLower = target.clone().sub(newLower).normalize();
      const currentEnd = newEnd.clone().sub(newLower).normalize();
      const qLowerWorld = new THREE.Quaternion()
        .setFromUnitVectors(currentEnd, desiredLower).multiply(lowerWorldQ);
      applyWorldRotation(lower, qLowerWorld);
      return { reachable, distance: rawDistance };
    }

    function applyCharacter(rec, frame) {
      const t = frame / FPS;
      rec.errors = [];
      rec.group.position.copy(rec.basePos);
      rec.group.rotation.copy(rec.baseRot);
      for (const [bone, transform] of rec.baseBoneTransforms) {
        bone.position.copy(transform.position);
        bone.quaternion.copy(transform.quaternion);
        bone.scale.copy(transform.scale);
      }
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
      const blendSetting = rec.schedule && rec.schedule.blendFrames !== undefined
        ? rec.schedule.blendFrames : undefined;
      const schedulePayload = rec.clipEntries.map((entry) => ({
        start: entry.sched.start || 0,
        loop: entry.sched.loop,
        speed: entry.sched.speed === undefined ? 1 : entry.sched.speed,
        duration: entry.clip.duration,
      }));
      const sampled = motionSample(schedulePayload, blendSetting, frame, FPS);
      rec.mixer.stopAllAction();
      for (const sample of sampled) {
        if (sample.weight <= 1e-6) continue;
        const entry = rec.clipEntries[sample.index];
        const sched = entry.sched;
        const act = entry.action;
        act.reset();
        act.setLoop(sched.loop === false ? THREE.LoopOnce : THREE.LoopRepeat,
          sched.loop === false ? 1 : Infinity);
        act.clampWhenFinished = sched.loop === false;
        act.play();
        act.time = sample.local;
        act.setEffectiveWeight(sample.weight);
        rec.mixer.update(0);
      }
      rec.obj.updateMatrixWorld(true);
      for (const contact of rec.contacts) {
        if (frame < (contact.start || 0) || frame >= (contact.end || 0)) continue;
        const bone = rec.contactBones.get(contact.bone) || rec.obj.getObjectByName(contact.bone);
        if (!bone) {
          rec.errors.push("missing contact bone: " + contact.bone);
          continue;
        }
        const offsetPos = new THREE.Vector3(...((contact.offset && contact.offset.pos) || [0, 0, 0]));
        const offsetQuat = new THREE.Quaternion(
          ...((contact.offset && contact.offset.quat) || [0, 0, 0, 1]));
        if (contact.kind === "grip" && typeof contact.target === "string"
            && propNodes.has(contact.target)) {
          const prop = propNodes.get(contact.target);
          rec.group.updateMatrixWorld(true);
          const wristPos = bone.getWorldPosition(new THREE.Vector3());
          const wristQuat = bone.getWorldQuaternion(new THREE.Quaternion());
          prop.wrapper.position.copy(wristPos)
            .add(offsetPos.clone().applyQuaternion(wristQuat));
          prop.wrapper.quaternion.copy(wristQuat.clone().multiply(offsetQuat));
          prop.wrapper.updateMatrixWorld(true);
          continue;
        }
        const target = resolvePoint(contact.target);
        if (!target) {
          rec.errors.push("missing contact target: " + String(contact.target));
          continue;
        }
        if (contact.kind === "sole") {
          rec.group.updateMatrixWorld(true);
          const wanted = target.clone().add(offsetPos);
          const actual = bone.getWorldPosition(new THREE.Vector3());
          const delta = wanted.sub(actual);
          const correction = boundedCorrection(
            [delta.x, delta.y, delta.z], [0, 0, 0], 0.03);
          rec.group.position.add(new THREE.Vector3(...correction.correction));
          rec.group.updateMatrixWorld(true);
          if (!correction.reachable) {
            rec.errors.push("unreachable sole contact beyond 3 cm pelvis correction");
          }
          const parentQ = bone.parent
            ? bone.parent.getWorldQuaternion(new THREE.Quaternion())
            : new THREE.Quaternion();
          bone.quaternion.copy(parentQ.invert().multiply(offsetQuat));
          bone.updateMatrixWorld(true);
        } else {
          const lower = bone.parent;
          const upper = lower && lower.parent;
          if (!lower || !upper) {
            rec.errors.push("unreachable contact: two-link chain missing for " + contact.bone);
            continue;
          }
          const desired = target.clone().add(offsetPos);
          const solved = solveLimb(upper, lower, bone, desired,
            new THREE.Vector3(0, 1, 0));
          if (!solved.reachable) {
            rec.errors.push("unreachable contact beyond link sum: " + contact.bone);
          }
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
            const localWant = wantDir.clone().applyQuaternion(qOldWorld.clone().invert()).normalize();
            const yawRaw = Math.atan2(localWant.x, localWant.z);
            const pitchRaw = Math.asin(Math.min(1, Math.max(-1, localWant.y)));
            const yawCap = 25 * Math.PI / 180;
            const pitchCap = 15 * Math.PI / 180;
            const yaw = Math.min(yawCap, Math.max(-yawCap, yawRaw));
            const pitch = Math.min(pitchCap, Math.max(-pitchCap, pitchRaw));
            const cappedLocal = new THREE.Vector3(
              Math.sin(yaw) * Math.cos(pitch), Math.sin(pitch),
              Math.cos(yaw) * Math.cos(pitch));
            const cappedWorld = cappedLocal.applyQuaternion(qOldWorld).normalize();
            const full = new THREE.Quaternion().setFromUnitVectors(curDir, cappedWorld);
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
      rec.wrapper.position.copy(rec.basePos);
      rec.wrapper.quaternion.copy(rec.baseQuat);
      rec.wrapper.rotation.set(rec.baseRot.x, rec.baseRot.y, rec.baseRot.z);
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
      for (const c of characters) {
        applyCharacter(c, frame);
        for (const message of c.errors) {
          if (!stats.errors.includes(message)) stats.errors.push(message);
        }
      }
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
