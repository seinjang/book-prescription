import { useFocusEffect, useLocalSearchParams, useRouter } from "expo-router";
import { openBrowserAsync } from "expo-web-browser";
import { useCallback, useEffect, useState } from "react";
import { ActivityIndicator, Image, KeyboardAvoidingView, Pressable, ScrollView, TextInput, useWindowDimensions, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { ABOUT, changeBook, dropBook, forgetMe, logout, readShelf, type Kept, type Shelf } from "@/lib/api";
import { forgetAge, readAge, type Age } from "@/lib/age";
import { groups } from "@/lib/cabinet";
import { probe } from "@/lib/bell";
import { goKakao } from "@/lib/kakao";
import { soon, stillReading, syncAsks, turnOff, turnOn } from "@/lib/reminder";
import { images } from "@/made/images";
import { AgeAsk } from "@/parts/AgeAsk";
import { Cover, coverOf } from "@/parts/BookCard";
import { Libraries } from "@/parts/Libraries";
import { Box, Button, cheer, Dot, INK, Pic, Sprite, tap, useStill, Words } from "@/parts/look";

const HEAD = 192;
type Tab = "bag" | "shelf"; // 약봉투는 읽을 책, 서재는 다 읽은 책
const FAILED = "저장하지 못했어요. 잠시 뒤 다시 해 주세요.";
const white = { fontSize: 15, lineHeight: 23, color: "#fff" } as const;

export default function My() {
  const router = useRouter();
  const inset = useSafeAreaInsets();
  const { width } = useWindowDimensions();
  const [shelf, setShelf] = useState<Shelf | null>(null);
  const [message, setMessage] = useState("");
  const [glad, setGlad] = useState(""); // 잘 됐을 때의 말
  const [open, setOpen] = useState<string | null>(null); // 펼친 책
  const [saving, setSaving] = useState(false);
  const [test, setTest] = useState(""); // 시험용 단추의 결과
  const [aging, setAging] = useState(false); // 나이를 묻는 중
  const [sure, setSure] = useState(false);
  const [frame, setFrame] = useState(0); // 서재 그림의 움직임
  const still = useStill();
  const opened = shelf?.done.find((book) => book.isbn === open);

  const { at, tab: asked } = useLocalSearchParams<{ at?: string; tab?: Tab }>(); // at은 알림을 누른 시각
  const [picked, setPicked] = useState<Tab | undefined>(asked);
  useEffect(() => setPicked(asked), [asked, at]);
  const tab = picked ?? (shelf?.done.length ? "shelf" : "bag"); // 다 읽은 책이 아직 없으면 약봉투부터 보여 준다
  const [bell, setBell] = useState<{ on: boolean; due: string[] }>({ on: false, due: [] });

  const load = useCallback(() => readShelf().then(
    async (now) => {
      setBell(await syncAsks(now.want.map((book) => book.isbn)).catch(() => ({ on: false, due: [] })));
      setShelf(now);
      setMessage("");
    },
    () => setMessage("책을 불러오지 못했어요. 인터넷 연결을 확인해 주세요."),
  ), []);
  useFocusEffect(useCallback(() => void load(), [load, at]));

  useEffect(() => {
    if (still) return;
    const next = setInterval(() => setFrame((n) => (n + 1) % 4), 900);
    return () => clearInterval(next);
  }, [still]);

  useEffect(() => {
    if (!shelf || !(message || glad)) return;
    const gone = setTimeout(() => {
      setMessage("");
      setGlad("");
    }, 5000);
    return () => clearTimeout(gone);
  }, [glad, message, shelf]);

  /** 저장하고 서재를 다시 읽는다. 저장하지 못하면 알려 주고 그대로 둔다 */
  async function save(change: Promise<unknown>, failed = FAILED) {
    setMessage("");
    setGlad("");
    setSaving(true);
    try {
      await change;
      await load();
      return true;
    } catch {
      setMessage(failed);
      return false;
    } finally {
      setSaving(false);
    }
  }

  /** 다 읽은 책은 약봉투에서 서재로 옮겨 꽂고, 감상을 묻는다 */
  async function finish(isbn: string) {
    if (!(await save(changeBook(isbn, { state: "done" })))) return;
    cheer();
    setPicked("shelf");
    setOpen(isbn);
    setGlad("서재에 꽂았다냥!");
  }

  async function forget() {
    if (!sure) return setSure(true);
    setSure(false);
    const linked = shelf?.linked;
    if (!(await save(forgetMe().then(() => Promise.all([turnOff(null), forgetAge()]))))) return;
    setGlad("기록을 모두 지웠어요.");
    if (!linked) return;
    const left = await goKakao().catch(() => false);
    await logout().catch(() => {}); // 카카오에 다녀오던 표시를 지운다
    setGlad(left ? "기록을 모두 지우고 카카오 연결도 끊었어요." : "기록은 모두 지웠어요. 카카오 연결은 카카오톡 설정의 '연결된 서비스 관리'에서 끊을 수 있어요.");
  }

  async function tie(age: Age | null) {
    setAging(!age);
    if (!age) return;
    if (age === "child") return setMessage("카카오 로그인은 만 14세부터 쓸 수 있어요.");
    let went = false;
    const done = await save(goKakao().then((ok) => (went = ok)), "로그인하지 못했다냥. 다시 눌러 봐라냥");
    if (!done || !went) return;
    cheer();
    setGlad("카카오에 잘 묶어 뒀다냥!");
  }

  async function toggleBell() {
    if (bell.on) return (await save(turnOff())) && setGlad("이제 묻지 않아요.");
    let on = false;
    await save(turnOn().then((ok) => (on = ok)));
    if (on) setGlad("책을 담고 2주 뒤 저녁 7시에 물어보겠다냥!");
    else setMessage("휴대폰 설정에서 책 처방전의 알림을 먼저 허용해 주세요.");
  }

  const roomW = Math.max(width, (inset.top + HEAD) * 1.625);
  return (
    <View style={{ flex: 1, backgroundColor: "#23405a" }}>
      <Image source={images["tile-warmth"]} resizeMode="repeat" style={{ position: "absolute", width: "100%", height: "100%", opacity: 0.5 }} />
      <ScrollView contentContainerStyle={{ paddingBottom: inset.bottom + 20 }}>
        <View style={{ height: inset.top + HEAD, overflow: "hidden", borderBottomWidth: 4, borderColor: INK }}>
          <Sprite name="room-study" cell={frame} cells={4} across={2} w={roomW} h={roomW / 1.625} style={{ position: "absolute", bottom: 0, left: 0 }} />
          <View style={{ position: "absolute", left: 24, width: Math.min(width * 0.52, 240), top: inset.top + 28 }}>
            <Words style={{ color: "#fff", fontSize: 16, fontWeight: "700", textShadowColor: INK, textShadowRadius: 1, textShadowOffset: { width: 2, height: 2 } }}>{tab === "bag" ? "내 약봉투" : "내 서재"}</Words>
            <Dot accessibilityRole="header" numberOfLines={2} adjustsFontSizeToFit style={{ fontSize: 30, lineHeight: 42, textShadowColor: INK, textShadowRadius: 1, textShadowOffset: { width: 3, height: 3 } }}>{!shelf ? " " : tab === "shelf" ? shelf.title : shelf.want.length ? `읽을 책 ${shelf.want.length}권` : "비어 있다냥"}</Dot>
          </View>
        </View>
        <View style={{ width: "100%", maxWidth: 480, alignSelf: "center", padding: 20, gap: 24 }}>
          {!shelf && (message ? <Button label="다시 열기" onPress={load} /> : <ActivityIndicator color="#f6c453" accessibilityLabel="서재를 여는 중" />)}
          {shelf && (
            <>
              <View accessibilityRole="tablist" style={{ flexDirection: "row", gap: 8 }}>
                <Tab name="약봉투" count={shelf.want.length} on={tab === "bag"} press={() => setPicked("bag")} />
                <Tab name="서재" count={shelf.done.length} on={tab === "shelf"} press={() => setPicked("shelf")} />
              </View>
              {tab === "bag" ? (
                <>
                  <View style={{ gap: 12 }}>
                    <Packet count={shelf.want.length} />
                    {shelf.want.map((book) => (
                      <Box key={book.isbn} line={3} style={{ padding: 12, gap: 10 }}>
                        <View style={{ flexDirection: "row", gap: 12, alignItems: "center" }}>
                          <Pic name={`book-${coverOf(book)}`} w={86} h={106} />
                          <Words style={{ flex: 1, fontSize: 14, lineHeight: 21, color: "#46516b" }}>
                            <Words style={{ fontWeight: "700", color: groups[book.group].dark }}>{groups[book.group].name}{"\n"}</Words>
                            <Words style={{ fontSize: 16, lineHeight: 23, fontWeight: "700", color: INK }}>{book.title}{"\n"}</Words>
                            {book.author}
                          </Words>
                        </View>
                        {bell.due.includes(book.isbn) ? (
                          <View style={{ padding: 12, gap: 8, borderWidth: 3, borderColor: INK, backgroundColor: "#ffe7a8" }}>
                            <Dot style={{ fontSize: 20, lineHeight: 28, color: INK, textAlign: "center" }}>약은 잘 들었냥?</Dot>
                            <Button kind="paper" label="다 읽었어요" onPress={() => finish(book.isbn)} />
                            <Button kind="paper" label="아직 읽는 중이에요" onPress={async () => (await save(stillReading(book.isbn))) && setGlad("천천히 읽어도 괜찮다냥")} />
                            <Button kind="paper" label="안 맞았어요" onPress={async () => (await save(dropBook(book.isbn))) && setGlad("약봉투에서 뺐다냥. 다른 처방을 받아 볼까냥?")} />
                          </View>
                        ) : (
                          <View style={{ flexDirection: "row", gap: 8 }}>
                            <Button kind="paper" label="다 읽었어요" onPress={() => finish(book.isbn)} style={{ flex: 2 }} />
                            <Button kind="paper" label="빼기" onPress={() => save(dropBook(book.isbn))} style={{ flex: 1 }} />
                          </View>
                        )}
                        <Libraries isbn={book.isbn} />
                      </Box>
                    ))}
                  </View>
                  {shelf.prescriptions.length > 0 && (
                    <View style={{ gap: 8 }}>
                      <Title text="지난 처방전" count="" />
                      {shelf.prescriptions.map((rx) => (
                        <Pressable
                          key={rx.id}
                          accessibilityRole="button"
                          onPress={() => {
                            tap();
                            router.push({ pathname: "/p/[id]", params: { id: rx.id } });
                          }}
                          style={({ pressed }) => ({ flexDirection: "row", alignItems: "center", gap: 10, minHeight: 52, paddingHorizontal: 14, paddingVertical: 8, borderLeftWidth: 8, borderColor: groups[rx.group].base, backgroundColor: "#fff6de", opacity: pressed ? 0.7 : 1 })}
                        >
                          <Words style={{ flex: 1, fontSize: 16, lineHeight: 23, fontWeight: "700", color: INK }}>{rx.symptom}</Words>
                          <Words style={{ fontSize: 14, color: "#46516b" }}>{rx.day}</Words>
                        </Pressable>
                      ))}
                    </View>
                  )}
                </>
              ) : (
                <View style={{ gap: 12 }}>
                  <Spines books={shelf.done} width={Math.min(width, 480) - 40} open={setOpen} />
                  <Words style={white}>{shelf.left > 0 ? `${shelf.left}권을 더 읽으면 읽은 책에 어울리는 칭호가 생겨요.` : "칭호는 다 읽은 책의 종류로 정해요. 책을 더 읽으면 바뀔 수 있어요."}</Words>
                </View>
              )}
              {shelf.login && !shelf.linked && (
                <Box style={{ padding: 14, gap: 12, alignItems: "center" }}>
                  <Dot style={{ fontSize: 18, lineHeight: 27, color: INK, textAlign: "center" }}>{shelf.want.length + shelf.done.length ? "책 잃어버리지 않게\n카카오로 묶어 둘까냥?" : "묶어 둔 책이 있으면\n불러오겠다냥"}</Dot>
                  <Pressable accessibilityRole="button" accessibilityLabel="카카오 로그인" onPress={async () => tie(await readAge())} style={({ pressed }) => ({ opacity: pressed ? 0.7 : 1 })}>
                    <Pic name="kakao-login" w={300} h={45} />
                  </Pressable>
                  {aging && <AgeAsk done={tie} />}
                </Box>
              )}
            </>
          )}
          <View style={{ gap: 12 }}>
            <Button label="새 처방 받기" onPress={() => router.push("/worry")} />
            <Button kind="line" label="물약 찬장으로 가기" onPress={() => router.dismissTo("/")} style={{ marginHorizontal: 4 }} />
            {shelf && (
              <>
                <Button kind="line" label={bell.on ? "재진 알림 끄기" : "재진 알림 켜기"} onPress={toggleBell} style={{ marginHorizontal: 4 }} />
                {__DEV__ && bell.on && (
                  <>
                    <Button kind="line" label="(시험용) 1분 뒤에 묻기" onPress={async () => (await save(soon())) && setTest(await probe().catch(String))} style={{ marginHorizontal: 4 }} />
                    <Words style={[white, { textAlign: "center" }]}>{test}</Words>
                  </>
                )}
                <Words style={[white, { textAlign: "center" }]}>{shelf.linked ? "카카오에 묶어 뒀어요. 웹이나 다른 기기에서도 로그인하면 볼 수 있어요." : "약봉투와 서재는 지금 이 휴대폰에서만 보여요. 앱을 지우면 볼 수 없어요."}</Words>
                {shelf.linked && <Button kind="line" label="로그아웃" onPress={async () => (await save(logout().then(() => turnOff(null)), "로그아웃하지 못했어요. 다시 눌러 주세요.")) && setGlad("로그아웃했어요. 다시 로그인하면 책이 다시 보여요.")} style={{ marginHorizontal: 4 }} />}
                <Pressable accessibilityRole="button" onPress={forget} style={{ minHeight: 44, justifyContent: "center" }}>
                  <Words style={[white, { textAlign: "center", textDecorationLine: "underline" }]}>{sure ? "처방전, 약봉투, 서재가 모두 사라지고 되돌릴 수 없어요. 한 번 더 누르면 지워요" : "내 기록 모두 지우기"}</Words>
                </Pressable>
              </>
            )}
            <Pressable accessibilityRole="link" onPress={() => void openBrowserAsync(ABOUT).catch(() => {})} style={{ minHeight: 44, justifyContent: "center" }}>
              <Words style={[white, { textAlign: "center", textDecorationLine: "underline" }]}>책 처방전 소개와 개인정보 안내</Words>
            </Pressable>
          </View>
        </View>
      </ScrollView>
      {opened && (
        <Review
          key={opened.isbn}
          book={opened}
          close={() => {
            setMessage("");
            setOpen(null);
          }}
          save={async (change) => (await save(change)) && setOpen(null)}
        />
      )}
      {(saving || !!message || !!glad) && ( // 어디를 보고 있어도 보이게 화면 아래에 띄운다
        <View pointerEvents="none" style={{ position: "absolute", left: 16, right: 16, bottom: inset.bottom + 12, alignItems: "center" }}>
          <Box style={{ paddingVertical: 12, paddingHorizontal: 16 }} color={saving || glad ? "#ffe7a8" : undefined}>
            <Words accessibilityRole="alert" style={{ fontSize: 16, lineHeight: 23, fontWeight: "700", color: saving || glad ? INK : "#8b2f4c" }}>{saving ? "까미가 정리하는 중이다냥..." : glad || message}</Words>
          </Box>
        </View>
      )}
    </View>
  );
}

function Title({ text, count }: { text: string; count: string }) {
  return (
    <Words accessibilityRole="header" style={{ fontSize: 17, lineHeight: 25, fontWeight: "600", color: "#fff" }}>
      {text} <Words style={{ color: "#ffe7a8" }}>{count}</Words>
    </Words>
  );
}

function Tab({ name, count, on, press }: { name: string; count: number; on: boolean; press: () => void }) {
  return (
    <Pressable
      accessibilityRole="tab"
      accessibilityState={{ selected: on }}
      accessibilityLabel={`${name} ${count}권`}
      onPress={() => {
        tap();
        press();
      }}
      style={{ flex: 1, minHeight: 52, alignItems: "center", justifyContent: "center", borderWidth: 3, borderColor: INK, borderBottomWidth: on ? 6 : 3, borderBottomColor: on ? "#c98a2b" : INK, backgroundColor: on ? "#f6c453" : "#fff6de" }}
    >
      <Dot style={{ fontSize: 20, lineHeight: 28, color: INK }}>{name} {count}</Dot>
    </Pressable>
  );
}

/** 약봉투 겉면. 아래에 읽을 책이 이어진다 */
function Packet({ count }: { count: number }) {
  return (
    <Box color="#fff6de" line={3} style={{ padding: 14, gap: 12, flexDirection: "row", alignItems: "center" }}>
      <View style={{ width: 52, height: 52, alignItems: "center", justifyContent: "center", borderWidth: 3, borderColor: "#b8323f" }}>
        <Dot style={{ fontSize: 26, lineHeight: 36, color: "#b8323f" }}>약</Dot>
      </View>
      <Words style={{ flex: 1, fontSize: 15, lineHeight: 23, color: INK }}>{count ? "처방받은 책을 담아 뒀어요. 다 읽으면 서재에 꽂혀요." : "처방전에서 \"약봉투에 담기\"를 누르면 읽을 책이 여기에 모여요."}</Words>
    </Box>
  );
}

/** 다 읽은 책이 꽂힌 책장. 책등을 누르면 별점과 한줄평이 나온다 */
function Spines({ books, width, open }: { books: Kept[]; width: number; open: (isbn: string) => void }) {
  const across = Math.floor((width - 16) / 46);
  const rows = Array.from({ length: Math.max(1, Math.ceil(books.length / across)) }, (_, i) => books.slice(i * across, (i + 1) * across));
  return (
    <View style={{ borderWidth: 3, borderColor: INK }}>
      {rows.map((row, i) => (
        <View key={i} style={{ height: 160, flexDirection: "row", alignItems: "flex-end", gap: 3, paddingHorizontal: 8, backgroundColor: "#2a1a24", borderBottomWidth: 14, borderColor: "#8a5240" }}>
          {!books.length && <Words style={[white, { flex: 1, alignSelf: "center", textAlign: "center" }]}>{"아직 비어 있어요.\n다 읽은 책이 여기 한 권씩 쌓여요."}</Words>}
          {row.map((book, k) => {
            const { base, dark, name } = groups[book.group];
            const tall = 118 + (((i * across + k + 1) * 7) % 4) * 6;
            const short = [...book.title.split(" : ")[0].replaceAll(" ", "")].slice(0, Math.floor((tall - 26) / 15));
            return (
              <Pressable
                key={book.isbn}
                accessibilityRole="button"
                accessibilityLabel={`${book.title}, ${name}, 별 ${book.stars}개`}
                onPress={() => {
                  tap();
                  open(book.isbn);
                }}
                style={({ pressed }) => ({ width: 43, height: tall, paddingTop: 7, backgroundColor: base, borderWidth: 3, borderBottomWidth: 0, borderColor: INK, transform: [{ translateY: pressed ? -8 : 0 }] })}
              >
                <View style={{ height: 3, backgroundColor: "#f6c453" }} />
                <View style={{ flex: 1, marginHorizontal: 5, paddingTop: 3, backgroundColor: dark }}>
                  <Words maxFontSizeMultiplier={1} style={{ fontSize: 13, lineHeight: 15, fontWeight: "700", color: "#fff", textAlign: "center" }}>{short.join("\n")}</Words>
                </View>
                <View style={{ height: 3, marginBottom: 7, backgroundColor: "#f6c453" }} />
              </Pressable>
            );
          })}
        </View>
      ))}
    </View>
  );
}

function Review({ book, close, save }: { book: Kept; close: () => void; save: (change: Promise<unknown>) => void }) {
  const inset = useSafeAreaInsets();
  const [stars, setStars] = useState(book.stars);
  const [note, setNote] = useState(book.note);
  return (
    <KeyboardAvoidingView behavior="padding" accessibilityViewIsModal style={{ position: "absolute", top: 0, right: 0, bottom: 0, left: 0, backgroundColor: "rgba(25,20,48,0.92)" }}>
      <ScrollView keyboardShouldPersistTaps="handled" contentContainerStyle={{ flexGrow: 1, justifyContent: "center", width: "100%", maxWidth: 480, alignSelf: "center", padding: 16, paddingTop: inset.top + 16, paddingBottom: inset.bottom + 16 }}>
        <Box style={{ padding: 18, gap: 14 }}>
          <View style={{ flexDirection: "row", gap: 14, alignItems: "center" }}>
            <Cover cover={coverOf(book)} title={book.title} />
            <View style={{ flex: 1, gap: 4 }}>
              <Words style={{ fontSize: 15, fontWeight: "700", color: groups[book.group].dark }}>{groups[book.group].name}</Words>
              <Words numberOfLines={5} style={{ fontSize: 17, lineHeight: 24, fontWeight: "700", color: INK }}>{book.title}</Words>
              <Words numberOfLines={2} style={{ fontSize: 14, lineHeight: 21, color: "#46516b" }}>{book.author}</Words>
            </View>
          </View>
          <Dot accessibilityRole="header" style={{ fontSize: 24, lineHeight: 34, color: INK, textAlign: "center" }}>약은 잘 들었냥?</Dot>
          <View style={{ flexDirection: "row", justifyContent: "center" }}>
            {[1, 2, 3, 4, 5].map((n) => (
              <Pressable
                key={n}
                accessibilityRole="button"
                accessibilityLabel={`별 ${n}개`}
                accessibilityState={{ selected: n === stars }}
                onPress={() => {
                  tap();
                  setStars(n === stars ? 0 : n);
                }}
                style={{ width: 48, height: 48, alignItems: "center", justifyContent: "center" }}
              >
                <Words maxFontSizeMultiplier={1} style={{ fontSize: 34, lineHeight: 42, color: n <= stars ? "#e09a1f" : "#b9c0b8" }}>★</Words>
              </Pressable>
            ))}
          </View>
          <TextInput
            accessibilityLabel="한줄평"
            value={note}
            onChangeText={setNote}
            maxLength={100}
            multiline
            submitBehavior="blurAndSubmit"
            returnKeyType="done"
            placeholder="한줄평. 나만 볼 수 있어요"
            placeholderTextColor="#6b7386"
            textAlignVertical="top"
            style={{ minHeight: 72, padding: 10, borderWidth: 2, borderColor: INK, backgroundColor: "#fff", fontSize: 16, lineHeight: 24, color: INK }}
          />
          <Button label="남기기" onPress={() => save(changeBook(book.isbn, { state: "done", stars, note }))} />
          <View style={{ flexDirection: "row", gap: 8 }}>
            <Button kind="paper" label="약봉투로 되돌리기" onPress={() => save(changeBook(book.isbn, { state: "want", stars, note }))} style={{ flex: 1 }} />
            <Button kind="paper" label="서재에서 빼기" onPress={() => save(dropBook(book.isbn))} style={{ flex: 1 }} />
          </View>
          <Button kind="paper" label="닫기" onPress={close} />
        </Box>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}
