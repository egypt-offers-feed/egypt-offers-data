// Branch coordinates -> nearest stores. Only stores that provide coordinates are used; nothing is invented.

const inRange = (lat, lng) => Number.isFinite(lat) && Number.isFinite(lng) && Math.abs(lat) <= 90 && Math.abs(lng) <= 180 && !(lat === 0 && lng === 0);

/** Accepts several likely shapes: store.branchList / store.locations / store.branches (array) of
 *  {name, lat, lng} | {name, latitude, longitude} | {name, coordinates:[lat,lng]}. */
export function branchesOf(storeRaw) {
  const arr = [storeRaw.branchList, storeRaw.locations, storeRaw.branches, storeRaw.branchesGeo].find(Array.isArray) || [];
  const out = [];
  for (const b of arr) {
    if (!b || typeof b !== 'object') continue;
    const lat = Number(b.lat ?? b.latitude ?? (Array.isArray(b.coordinates) ? b.coordinates[0] : undefined));
    const lng = Number(b.lng ?? b.lon ?? b.longitude ?? (Array.isArray(b.coordinates) ? b.coordinates[1] : undefined));
    if (!inRange(lat, lng)) continue;
    out.push({ name: typeof b.name === 'string' ? b.name : '', address: typeof b.address === 'string' ? b.address : '', city: typeof b.city === 'string' ? b.city : '', lat, lng });
  }
  return out;
}

export function haversineKm(a, b) {
  const R = 6371; const rad = (x) => (x * Math.PI) / 180;
  const dLat = rad(b.lat - a.lat), dLng = rad(b.lng - a.lng);
  const h = Math.sin(dLat / 2) ** 2 + Math.cos(rad(a.lat)) * Math.cos(rad(b.lat)) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
}

/** storesMap: Map(storeName -> {branches:[{name,lat,lng}]}). Returns branches sorted by distance. */
export function nearestBranches(storesMap, pos, { limit = 6, maxKm = 80 } = {}) {
  const all = [];
  for (const [store, info] of storesMap) {
    for (const b of (info && info.geo) || []) all.push({ store, ...b, km: haversineKm(pos, b) });
  }
  all.sort((a, b) => a.km - b.km);
  return all.filter((b) => b.km <= maxKm).slice(0, limit);
}

export function hasAnyCoordinates(storesMap) {
  for (const info of storesMap.values()) if (info && info.geo && info.geo.length) return true;
  return false;
}
