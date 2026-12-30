/** 위험한 표현이 있는지 휴대폰 안에서 먼저 본다. 규칙은 서버의 crisis.py에서 가져온다 */
export const hasRisk = (pattern: string, text: string) => new RegExp(pattern).test(text.replace(/[^\p{L}]+/gu, ""));
