import * as Notifications from "expo-notifications";
import { useEffect } from "react";

// 앱을 보고 있을 때도 띠로 보여 준다. 소리는 내지 않는다
Notifications.setNotificationHandler({
  handleNotification: async () => ({ shouldShowBanner: true, shouldShowList: true, shouldPlaySound: false, shouldSetBadge: false }),
});

export const allowed = async () => (await Notifications.getPermissionsAsync()).granted;
export const askAllowed = async () => (await Notifications.requestPermissionsAsync({ ios: { allowAlert: true, allowBadge: false, allowSound: false } })).granted;

/** 예약을 모두 지우고 새로 한다. 잠금 화면에 보이므로 책 제목, 증상, 고민은 넣지 않는다 */
export async function ring(times: number[]) {
  await Notifications.cancelAllScheduledNotificationsAsync();
  for (const time of times)
    await Notifications.scheduleNotificationAsync({
      content: { title: "약은 잘 들었냥?", body: "까미가 서재에서 기다리고 있어요.", sound: false },
      trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: time },
    });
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
