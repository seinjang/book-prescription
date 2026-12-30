import { useFonts } from "expo-font";
import { Stack } from "expo-router";
import * as SplashScreen from "expo-splash-screen";
import { StatusBar } from "expo-status-bar";
import { useEffect } from "react";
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
