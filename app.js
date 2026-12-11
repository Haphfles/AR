const viewer=document.querySelector('#viewer');
const file=document.querySelector('#file');
const notice=document.querySelector('#notice');
const sample=document.querySelector('#sample');
let objectURL=null;
document.querySelector('#reset').addEventListener('click',()=>{viewer.cameraOrbit='35deg 70deg 4.5m';viewer.cameraTarget='auto auto auto';viewer.fieldOfView='auto';});
file.addEventListener('change',()=>{const chosen=file.files[0];if(!chosen)return;if(!chosen.name.toLowerCase().endsWith('.glb')){notice.hidden=false;notice.textContent='Please choose a self-contained .glb file.';return;}if(objectURL)URL.revokeObjectURL(objectURL);objectURL=URL.createObjectURL(chosen);viewer.src=objectURL;viewer.removeAttribute('ios-src');viewer.setAttribute('ar-modes','webxr quick-look');document.querySelector('#model-name').textContent=chosen.name;document.querySelector('#model-help').textContent='Your model · available in this session';sample.hidden=false;notice.hidden=false;notice.textContent='Custom files work in the 3D preview. On iPhone, AR Quick Look attempts to convert your model. On Android, local files need a WebXR-compatible browser; Scene Viewer requires a publicly hosted model URL.';});
sample.addEventListener('click',()=>{viewer.src='assets/concept.glb';viewer.setAttribute('ar-modes','webxr scene-viewer quick-look');document.querySelector('#model-name').textContent='The Orange Star';document.querySelector('#model-help').textContent='A simple sample to test your space.';notice.hidden=true;sample.hidden=true;file.value='';if(objectURL){URL.revokeObjectURL(objectURL);objectURL=null;}});
viewer.addEventListener('error',()=>{notice.hidden=false;notice.textContent='Could not load this model. Please try a valid self-contained .glb file.';});
