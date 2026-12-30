import { Redirect, useLocalSearchParams, useRouter } from "expo-router";
import { useState } from "react";
import { Share } from "react-native";
import { SITE } from "@/lib/api";
import { booksOf, findSymptom, groups, type Symptom } from "@/lib/cabinet";
import { swap } from "@/lib/shelf";
import { BookCard } from "@/parts/BookCard";
import { Button, Dot, INK } from "@/parts/look";
import { Room } from "@/parts/Room";

export default function Page() {
  const { slug } = useLocalSearchParams<{ slug: string }>();
  const symptom = findSymptom(slug);
  return symptom ? <Prescription symptom={symptom} /> : <Redirect href="/" />;
}

function Prescription({ symptom }: { symptom: Symptom }) {
  const router = useRouter();
  const params = useLocalSearchParams<{ book?: string; fresh?: string }>();
  const books = booksOf(symptom.slug);
  const [book, setBook] = useState(() => books.find((b) => b.isbn === params.book) ?? books[0]);
  const g = groups[symptom.group];

  const share = () =>
    Share.share({
      message: `${symptom.name}, 지금 필요한 건 ${g.name}. 너는 지금 뭐가 필요하냥?`,
      url: `${SITE}/symptoms/${symptom.slug}?book=${book.isbn}&from=share`,
    }).catch(() => {}); // 공유 창을 닫으면 오류로 알려 주는 기기가 있다

  return (
    <Room group={symptom.group} potion={symptom.slug} cover={book.cover} fresh={params.fresh === "1"} turn={book.isbn}>
      <BookCard key={book.isbn} book={{ ...book, text: book.why }} dark={g.dark} swap={books.length > 1 ? (reason) => setBook(swap(books, book, reason)) : undefined}>
        <Dot accessibilityRole="header" style={{ fontSize: 24, lineHeight: 34, color: INK }}>{symptom.name}</Dot>
      </BookCard>
      <Button label="처방전 공유하기" onPress={share} />
      <Button kind="line" label="물약 찬장으로 돌아가기" onPress={() => router.dismissTo("/")} style={{ marginHorizontal: 4 }} />
    </Room>
  );
}
