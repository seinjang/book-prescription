import { useFonts } from "expo-font";
import { Stack, useRouter } from "expo-router";
import * as SplashScreen from "expo-splash-screen";
import { StatusBar } from "expo-status-bar";
import { useEffect } from "react";
import { useBellTap } from "@/lib/bell";
import { DOT } from "@/parts/look";

SplashScreen.preventAutoHideAsync();

export default function Layout() {
  const [ready, failed] = useFonts({ [DOT]: require("../../assets/Galmuri11-Bold.ttf") });
  const open = ready || !!failed; // 글꼴을 못 읽어도 앱은 열린다
  useEffect(() => {
    if (open) SplashScreen.hide();
  }, [open]);
  if (!open) return null;
  return (
    <>
      <StatusBar style="light" />
      <Bell />
      <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: "#191430" } }}>
        <Stack.Screen name="index" />
        <Stack.Screen name="brew/[slug]" options={{ animation: "fade" }} />
        <Stack.Screen name="rx/[slug]" options={{ animation: "fade" }} />
        <Stack.Screen name="worry" />
        <Stack.Screen name="p/[id]" options={{ animation: "fade" }} />
        <Stack.Screen name="my" />
        <Stack.Screen name="help" options={{ animation: "fade", contentStyle: { backgroundColor: "#f3f7f8" } }} />
      </Stack>
    </>
  );
}

/** 재진 알림을 누르면 약봉투를 연다. 이미 보고 있어도 새로 읽게 누른 시각을 함께 보낸다 */
function Bell() {
  const router = useRouter();
  useBellTap(() => router.navigate({ pathname: "/my", params: { tab: "bag", at: Date.now() } }));
  return null;
}
