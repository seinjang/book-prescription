import { AGES, saveAge, type Age } from "@/lib/age";
import { Box, Button, Dot, INK, Words } from "./look";

export function AgeAsk({ done }: { done: (age: Age) => void }) {
  return (
    <Box color="#fff6de" line={3} style={{ padding: 16, gap: 10 }}>
      <Dot accessibilityRole="header" style={{ fontSize: 22, lineHeight: 31, color: INK, textAlign: "center" }}>몇 살이냥?</Dot>
      <Words style={{ fontSize: 15, lineHeight: 23, color: INK }}>나이에 따라 쓸 수 있는 기능이 달라요. 답은 이 휴대폰에만 적어 둬요.</Words>
      {AGES.map(([age, text]) => (
        <Button
          key={age}
          kind="paper"
          label={text}
          onPress={() => {
            saveAge(age);
            done(age);
          }}
        />
      ))}
    </Box>
  );
}
