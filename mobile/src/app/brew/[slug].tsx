import { Redirect, useLocalSearchParams, useRouter } from "expo-router";
import { useEffect, useState } from "react";
import { booksOf, findSymptom, groups, type Symptom } from "@/lib/cabinet";
import { Brew, type Potion } from "@/parts/Brew";

const BREW_MS = 5000;

export default function Page() {
  const { slug } = useLocalSearchParams<{ slug: string }>();
  const symptom = findSymptom(slug);
  return symptom ? <Warm symptom={symptom} /> : <Redirect href="/" />;
}

function Warm({ symptom }: { symptom: Symptom }) {
  const router = useRouter();
  const [potion, setPotion] = useState<Potion | null>(null);
  useEffect(() => {
    const timer = setTimeout(() => setPotion({ slug: symptom.slug, liquid: groups[symptom.group].liquid }), BREW_MS);
    return () => clearTimeout(timer);
  }, [symptom]);

  function drink(fresh: "1" | "") {
    const books = booksOf(symptom.slug);
    const book = books[Math.floor(Math.random() * books.length)]; // 같은 물약이라도 마실 때마다 다른 책이 나온다
    // 뒤로 가면 조제 화면이 아니라 약장으로 돌아간다
    router.replace({ pathname: "/rx/[slug]", params: { slug: symptom.slug, book: book.isbn, fresh } });
  }
  return (
    <Brew hello="고른 물약을 데우는 중이다냥" base="고른 물약" plain="딱 맞게 데운 오늘의 물약" potion={potion} drink={() => drink("1")} skip={() => drink("")} />
  );
}
