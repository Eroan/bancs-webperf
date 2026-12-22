import * as THREE from "three"; globalThis.THREE = THREE; const { Scene, PerspectiveCamera, WebGLRenderer, BoxGeometry, MeshStandardMaterial, Mesh, DirectionalLight } = THREE;
const r = new WebGLRenderer({ canvas: document.querySelector('canvas') }), s = new Scene(), c = new PerspectiveCamera(50, 1, 0.1, 10);
c.position.z = 3; s.add(new DirectionalLight(0xffffff, 3), new Mesh(new BoxGeometry(), new MeshStandardMaterial({ color: 0x3366cc }))); r.render(s, c);
