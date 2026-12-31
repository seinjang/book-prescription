import AsyncStorage from "@react-native-async-storage/async-storage";

/** 나이를 한 번만 묻고 휴대폰에만 적어 둔다. 약봉투와 서재는 만 14세부터, 고민 쓰기는 만 18세부터 쓸 수 있다 */
export type Age = "child" | "teen" | "adult";
export const AGES: [Age, string][] = [["child", "만 14세 미만"], ["teen", "만 14~17세"], ["adult", "만 18세 이상"]];

const KEY = "age-1";
export const readAge = () => AsyncStorage.getItem(KEY).catch(() => null) as Promise<Age | null>;
export const saveAge = (age: Age) => AsyncStorage.setItem(KEY, age).catch(() => {}); // 못 적으면 다음에 다시 묻는다
export const forgetAge = () => AsyncStorage.removeItem(KEY).catch(() => {});
