// PC 브라우저에서 화면을 확인할 때만 쓴다. 알림 대신 예약한 시각을 콘솔에 남긴다
export const allowed = async () => true;
export const askAllowed = async () => !location.search.includes("denied");
export const ring = async (times: number[]) => console.log("bells", JSON.stringify(times));
export const probe = async () => "PC에서는 알림이 오지 않아요";
export const useBellTap = (_open: () => void) => {};
