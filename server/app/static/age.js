// 나이를 한 번만 묻고 이 기기에만 적어 둔다. 약봉투와 서재는 만 14세부터, 고민 쓰기는 만 18세부터 쓸 수 있다
const AGE = "age-1";
const AGES = { child: "만 14세 미만", teen: "만 14~17세", adult: "만 18세 이상" };

function savedAge() {
  try {
    return localStorage.getItem(AGE);
  } catch {
    return null; // 저장을 막아 둔 브라우저에서는 다시 묻는다
  }
}

// child, teen, adult 가운데 하나. 답하지 않고 닫으면 빈 값
function askAge() {
  const known = savedAge();
  if (known) return Promise.resolve(known);
  const box = document.createElement("dialog");
  box.className = "card age";
  box.setAttribute("aria-labelledby", "age-title");
  const buttons = Object.entries(AGES).map(([value, text]) => `<button value="${value}">${text}</button>`);
  box.innerHTML = `<form method="dialog"><h2 class="dot" id="age-title">몇 살이냥?</h2><p>나이에 따라 쓸 수 있는 기능이 달라요. 답은 이 기기에만 적어 둬요.</p>${buttons.join("")}<button class="shut" value="" aria-label="닫기">×</button></form>`;
  document.body.append(box);
  box.showModal();
  return new Promise((resolve) =>
    box.addEventListener("close", () => {
      const age = box.returnValue;
      box.remove();
      try {
        if (age) localStorage.setItem(AGE, age);
      } catch {}
      resolve(age);
    }),
  );
}
