self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.toLowerCase().includes('dabi'))await caches.delete(k);await self.clients.claim()})()));
// Network-only during development to prevent stale application versions.
