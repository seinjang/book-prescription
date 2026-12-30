import * as Location from "expo-location";
import { useEffect, useRef, useState } from "react";
import { Linking, Pressable, View } from "react-native";
import { readLibraries, readLoan, readPlaces } from "@/lib/api";
import { regions } from "@/lib/cabinet";
import { byDistance, farText, kmTo, regionNear, townOf, type Library, type Spot } from "@/lib/places";
import { Button, INK, tap, Words } from "./look";

const SHOW = 3; // 한 번에 보여 줄 도서관 수
const line = { fontSize: 15, lineHeight: 23, color: INK } as const;
const link = { fontSize: 15, lineHeight: 36, color: "#1c5d75", fontWeight: "600", textDecorationLine: "underline" } as const;
const open = (url: string) => void Linking.openURL(url).catch(() => {});

// 다른 책에서도 이어서 쓴다. 앱을 끄면 사라지고 서버로 보내지 않는다
let here: Spot | null = null;
let region = "";

async function locate(): Promise<Spot> {
  const { granted } = await Location.requestForegroundPermissionsAsync();
  if (!granted) throw new Error("denied");
  let found = await Location.getLastKnownPositionAsync({ maxAge: 600000 });
  if (!found) {
    // 기다리는 시간은 새로 찾을 때만 잰다. 미리 재면 이미 찾은 뒤에 오류가 뜬다
    const slow = new Promise<never>((_, reject) => setTimeout(() => reject(new Error("slow")), 10000));
    found = await Promise.race([Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.Balanced }), slow]);
  }
  return [found.coords.latitude, found.coords.longitude];
}

/** 책마다 있는 "도서관 찾기" */
export function Libraries({ isbn }: { isbn: string }) {
  const [shown, setShown] = useState(false);
  return (
    <View>
      <Button kind="paper" label={shown ? "도서관 찾기 닫기" : "도서관 찾기"} onPress={() => setShown(!shown)} />
      {shown && <Finder isbn={isbn} />}
    </View>
  );
}

function Finder({ isbn }: { isbn: string }) {
  const [say, setSay] = useState("내 위치는 이 휴대폰 안에서만 쓰고 서버로 보내지 않아요.");
  const [choosing, setChoosing] = useState(false); // 시·도 목록을 펼쳤는지
  const [all, setAll] = useState<Library[]>([]);
  const [town, setTown] = useState("");
  const [count, setCount] = useState(SHOW);
  const turn = useRef(0); // 지역을 빨리 바꾸면 늦게 온 답은 버린다

  async function search() {
    const mine = ++turn.current;
    setAll([]);
    setTown("");
    setCount(SHOW);
    setChoosing(false);
    setSay("책이 있는 도서관을 찾는 중이에요...");
    try {
      const found = await readLibraries(isbn, region);
      if (mine !== turn.current) return;
      setAll(here ? byDistance(here, found) : found);
      setSay(!found.length ? "이 지역에는 이 책을 가진 도서관이 없어요. 다른 시·도도 골라 보세요." : here ? "" : `${found.length}곳에 있어요. 시·군·구를 골라 주세요.`);
    } catch {
      if (mine === turn.current) setSay("지금은 도서관을 찾을 수 없어요. 잠시 뒤 다시 해 주세요.");
    }
  }
  useEffect(() => {
    if (region) search(); // 다른 책에서 이미 고른 지역을 이어서 쓴다
    return () => void (turn.current = -1);
  }, []);

  async function near() {
    const mine = ++turn.current;
    setAll([]);
    setSay("위치를 확인하는 중이에요...");
    let spot: Spot;
    try {
      spot = await locate();
    } catch {
      if (mine === turn.current) setSay("위치를 알 수 없어요. 휴대폰 설정에서 위치를 허용하거나 시·도를 골라 주세요.");
      return;
    }
    try {
      const code = regionNear(spot, await readPlaces());
      if (mine !== turn.current) return;
      [here, region] = [spot, code];
    } catch {
      if (mine === turn.current) setSay("지금은 가까운 곳을 찾을 수 없어요. 시·도를 골라 주세요.");
      return;
    }
    search();
  }

  const towns = here ? [] : [...new Set(all.map((library) => townOf(region, library)))].sort((a, b) => a.localeCompare(b, "ko"));
  const list = here ? all : town ? all.filter((library) => townOf(region, library) === town) : [];
  return (
    <View style={{ marginTop: 8, padding: 12, gap: 10, backgroundColor: "#dfe6e4" }}>
      <Button kind="paper" label="내 위치에서 가까운 곳" onPress={near} />
      <Button kind="paper" label={!here && region ? `${regions[region]}에서 찾는 중. 바꾸기` : "시·도로 찾기"} onPress={() => setChoosing(!choosing)} />
      {choosing && (
        <Chips
          names={Object.values(regions)}
          chosen={here ? "" : regions[region]}
          pick={(name) => {
            here = null;
            region = Object.keys(regions).find((code) => regions[code] === name)!;
            search();
          }}
        />
      )}
      {!!say && !town && <Words accessibilityLiveRegion="polite" style={line}>{say}</Words>}
      {towns.length > 0 && !choosing && (
        <Chips
          names={towns}
          chosen={town}
          pick={(name) => {
            setTown(name);
            setCount(SHOW);
          }}
        />
      )}
      {list.length > 0 && <Words style={line}>대출 여부는 어제 기준이에요. 가기 전에 도서관에 확인해 주세요.</Words>}
      {list.slice(0, count).map((library, i) => <Row key={library.code} isbn={isbn} library={library} first={i === 0} />)}
      {list.length > count && <Button kind="paper" label="더 보기" onPress={() => setCount(count + SHOW)} />}
    </View>
  );
}

function Chips({ names, chosen, pick }: { names: string[]; chosen: string; pick: (name: string) => void }) {
  return (
    <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 6 }}>
      {names.map((name) => (
        <Pressable
          key={name}
          accessibilityRole="button"
          accessibilityState={{ selected: name === chosen }}
          onPress={() => {
            tap();
            pick(name);
          }}
          style={{ minHeight: 44, minWidth: 52, paddingHorizontal: 10, justifyContent: "center", borderWidth: 2, borderColor: INK, backgroundColor: name === chosen ? "#f6c453" : "#fff" }}
        >
          <Words style={{ fontSize: 15, fontWeight: "600", color: INK, textAlign: "center" }}>{name}</Words>
        </Pressable>
      ))}
    </View>
  );
}

const LOAN = { ask: "대출 확인", busy: "확인 중", yes: "대출 가능", no: "대출 중", call: "전화로 확인" };
const LOAN_COLOR = { ask: "#fff", busy: "#fff", yes: "#bfe3b4", no: "#f3c6c6", call: "#fff" };

function Row({ isbn, library, first }: { isbn: string; library: Library; first: boolean }) {
  const [loan, setLoan] = useState<keyof typeof LOAN>("ask");
  async function check() {
    if (loan !== "ask") return;
    setLoan("busy");
    // 한도가 찼거나 정보나루가 답하지 않을 때는 도서관 전화번호로 안내한다
    setLoan(await readLoan(isbn, library.code).then(({ available }) => (available ? "yes" : "no"), () => "call"));
  }
  useEffect(() => {
    if (first) check(); // 정보나루에 도서관마다 따로 물어야 해서 맨 위 한 곳만 바로 묻는다
  }, []);
  return (
    <View style={{ padding: 12, gap: 2, backgroundColor: "#fff" }}>
      <View style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
        <Words style={{ flex: 1, fontSize: 16, lineHeight: 23, fontWeight: "700", color: INK }}>
          {library.name} <Words style={{ fontWeight: "400", color: "#46516b" }}>{here ? farText(kmTo(here, library)) : ""}</Words>
        </Words>
        <Pressable accessibilityRole="button" accessibilityLiveRegion="polite" disabled={loan !== "ask"} hitSlop={8} onPress={check} style={{ paddingVertical: 6, paddingHorizontal: 8, borderWidth: 2, borderColor: INK, backgroundColor: LOAN_COLOR[loan] }}>
          <Words style={{ fontSize: 14, fontWeight: "700", color: INK }}>{LOAN[loan]}</Words>
        </Pressable>
      </View>
      <Words style={line}>{library.address}</Words>
      <View style={{ flexDirection: "row", gap: 20 }}>
        {!!library.lat && <Words accessibilityRole="link" style={link} onPress={() => open(`https://map.kakao.com/link/map/${encodeURIComponent(library.name.replaceAll(",", " "))},${library.lat},${library.lng}`)}>지도 보기</Words>}
        {/^[\d-]{7,}$/.test(library.tel) && <Words accessibilityRole="link" style={link} onPress={() => open(`tel:${library.tel}`)}>{library.tel}</Words>}
      </View>
      {library.closed.length > 1 && <Words style={[line, { color: "#46516b" }]}>쉬는 날: {library.closed}</Words>}
    </View>
  );
}
