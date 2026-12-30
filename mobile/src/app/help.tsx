import { useRouter } from "expo-router";
import { StatusBar } from "expo-status-bar";
import { Linking, Pressable, ScrollView, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { Words } from "@/parts/look";

const INK = "#22323a";
const DEEP = "#1f4f63";
const text = { fontSize: 17, lineHeight: 29, color: INK } as const;
const dial = (number: string) => void Linking.openURL(`tel:${number}`).catch(() => {}); // 전화가 안 되는 기기에서도 번호는 보인다

/** 위기 안내. 게임 그림과 연출을 쓰지 않고, 인터넷 없이도 열린다 */
export default function Help() {
  const router = useRouter();
  const inset = useSafeAreaInsets();
  return (
    <>
      <StatusBar style="dark" />
      <ScrollView
        style={{ backgroundColor: "#f3f7f8" }}
        contentContainerStyle={{ width: "100%", maxWidth: 480, alignSelf: "center", paddingTop: inset.top + 36, paddingBottom: inset.bottom + 24, paddingHorizontal: 24, gap: 20 }}
      >
        <Words accessibilityRole="header" style={{ fontSize: 26, lineHeight: 38, fontWeight: "700", color: INK }}>{"많이 힘드셨겠어요.\n이야기해 줘서 고마워요."}</Words>
        <Words style={text}>지금은 책보다 사람의 목소리가 먼저였으면 해요. 무슨 말을 할지 정리되지 않아도 괜찮아요. 전화로 “지금 힘들어요”라고만 말해도 돼요.</Words>
        <Call name="자살예방상담전화" when="24시간 상담" number="109" first />
        <Call name="정신건강 위기상담전화" when="24시간, 가까운 센터로 연결" number="1577-0199" />
        <Words style={text}>
          지금 바로 위험하다고 느끼면 <Words accessibilityRole="link" onPress={() => dial("119")} style={{ color: DEEP, fontWeight: "700", textDecorationLine: "underline" }}>119</Words>에 전화해 주세요. 믿을 수 있는 사람에게 곁에 있어 달라고 해도 좋아요.
        </Words>
        <Words style={text}>주변 사람이 걱정돼서 쓴 글이라도 괜찮아요. 그 걱정도 109에 이야기해 보세요.</Words>
        <Words style={{ fontSize: 14, lineHeight: 22, color: "#4a5f69" }}>방금 쓴 글은 저장하지 않았어요.</Words>
        <Pressable accessibilityRole="button" onPress={() => router.dismissTo("/")} style={{ minHeight: 44, justifyContent: "center" }}>
          <Words style={{ fontSize: 16, fontWeight: "600", color: DEEP, textDecorationLine: "underline" }}>처음 화면으로 돌아가기</Words>
        </Pressable>
      </ScrollView>
    </>
  );
}

function Call({ name, when, number, first }: { name: string; when: string; number: string; first?: boolean }) {
  const color = first ? "#fff" : DEEP;
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={`${name} ${number} 전화하기`}
      onPress={() => dial(number.replace("-", ""))}
      style={({ pressed }) => ({ flexDirection: "row", alignItems: "center", gap: 16, padding: 18, borderWidth: 1, borderColor: first ? DEEP : "#8aa7b2", borderRadius: 10, backgroundColor: first ? DEEP : "#fff", opacity: pressed ? 0.7 : 1 })}
    >
      <View style={{ flex: 1 }}>
        <Words style={{ fontSize: 16, lineHeight: 24, fontWeight: "600", color }}>{name}</Words>
        <Words style={{ fontSize: 14, lineHeight: 21, color }}>{when}</Words>
      </View>
      <Words style={{ fontSize: 22, fontWeight: "700", color }}>{number}</Words>
    </Pressable>
  );
}
