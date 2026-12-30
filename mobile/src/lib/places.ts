export type Library = { code: string; name: string; address: string; tel: string; closed: string; lat: number; lng: number };
export type Spot = [number, number]; // 위도, 경도

/** 두 곳 사이의 거리(km) */
export function distance([lat1, lng1]: Spot, [lat2, lng2]: Spot) {
  const rad = Math.PI / 180;
  const a = Math.sin(((lat2 - lat1) * rad) / 2) ** 2 + Math.cos(lat1 * rad) * Math.cos(lat2 * rad) * Math.sin(((lng2 - lng1) * rad) / 2) ** 2;
  return 12742 * Math.asin(Math.sqrt(a));
}

/** 가장 가까운 도서관이 있는 시·도. 내 위치를 서버로 보내지 않으려고 휴대폰에서 찾는다 */
export const regionNear = (here: Spot, places: [number, number, string][]) =>
  places.reduce((best, place) => (distance(here, [place[0], place[1]]) < distance(here, [best[0], best[1]]) ? place : best))[2];

/** 위치를 모르는 도서관은 맨 뒤로 보낸다 */
export const kmTo = (here: Spot, library: Library) => (library.lat ? distance(here, [library.lat, library.lng]) : Infinity);
export const byDistance = (here: Spot, list: Library[]) => [...list].sort((a, b) => (kmTo(here, a) < kmTo(here, b) ? -1 : 1));

export const farText = (km: number) => (km === Infinity ? "" : km < 1 ? `${Math.round(km * 100) * 10}m` : `${km.toFixed(1)}km`);

/** 주소의 둘째 낱말이 시·군·구다. 세종은 시·군·구가 없어 하나로 묶는다 */
export const townOf = (region: string, library: Library) => (region === "29" ? "세종시" : library.address.split(" ")[1] || "기타");
