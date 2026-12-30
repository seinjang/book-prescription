import * as Notifications from "expo-notifications";
import { useEffect } from "react";
import { plan } from "@/lib/asks";

// 앱을 보고 있을 때도 띠로 보여 준다. 소리는 내지 않는다
Notifications.setNotificationHandler({
  handleNotification: async () => ({ shouldShowBanner: true, shouldShowList: true, shouldPlaySound: false, shouldSetBadge: false }),
});

export const allowed = async () => (await Notifications.getPermissionsAsync()).granted;
export const askAllowed = async () => (await Notifications.requestPermissionsAsync({ ios: { allowAlert: true, allowBadge: false, allowSound: false } })).granted;

/**
 * 예약을 times에 맞춘다. 잠금 화면에 보이므로 책 제목, 증상, 고민은 넣지 않는다.
 * "모두 지우기"는 쓰지 않는다. 다 지우기 전에 끝났다고 답해서, 뒤이어 한 새 예약까지 지워질 수 있다
 */
export async function ring(times: number[]) {
  const now = await Notifications.getAllScheduledNotificationsAsync();
  const { add, drop } = plan(times, now.map((one) => one.identifier));
  for (const id of drop) await Notifications.cancelScheduledNotificationAsync(id);
  for (const { id, time } of add)
    await Notifications.scheduleNotificationAsync({
      identifier: id,
      content: { title: "약은 잘 들었냥?", body: "까미가 서재에서 기다리고 있어요.", sound: false },
      trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: time },
    });
}

/** 개발용. 휴대폰에 실제로 잡힌 예약과 알림 설정 */
export async function probe() {
  const all = await Notifications.getAllScheduledNotificationsAsync();
  const { granted, ios } = await Notifications.getPermissionsAsync();
  const yes = (value?: boolean | null) => (value ? "켜짐" : "꺼짐");
  return `예약 ${all.length}개, 알림 허용 ${yes(granted)}, 잠금 화면 ${yes(ios?.allowsDisplayOnLockScreen)}, 알림 센터 ${yes(ios?.allowsDisplayInNotificationCenter)}, 배너 ${ios?.alertStyle ? "켜짐" : "꺼짐"}`;
}

/** 알림을 누르고 들어왔을 때 한 번 부른다 */
export function useBellTap(open: () => void) {
  const response = Notifications.useLastNotificationResponse();
  useEffect(() => {
    if (!response) return;
    Notifications.clearLastNotificationResponse();
    open();
  }, [response]);
}
