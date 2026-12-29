// 책마다 있는 "도서관 찾기"
const SHOW = 3; // 한 번에 보여 줄 도서관 수
let here = null; // [위도, 경도]. 이 페이지 안에서만 들고 있다
let region = "";

const json = async (url) => {
  const response = await fetch(url);
  if (!response.ok) throw new Error(response.status);
  return response.json();
};

function distance([lat1, lng1], [lat2, lng2]) {
  const rad = Math.PI / 180;
  const a = Math.sin(((lat2 - lat1) * rad) / 2) ** 2 + Math.cos(lat1 * rad) * Math.cos(lat2 * rad) * Math.sin(((lng2 - lng1) * rad) / 2) ** 2;
  return 12742 * Math.asin(Math.sqrt(a)); // km
}

const locate = () =>
  new Promise((resolve, reject) =>
    navigator.geolocation.getCurrentPosition(({ coords }) => resolve([coords.latitude, coords.longitude]), reject, { timeout: 10000, maximumAge: 600000 }),
  );

function el(tag, text, props = {}) {
  return Object.assign(document.createElement(tag), { textContent: text, ...props });
}

document.querySelectorAll(".find").forEach((button) => {
  const box = button.closest(".card").querySelector(".libs");
  const book = `/v1/books/${button.dataset.book}/libraries`;
  let all = [];
  let found = [];
  let shown = 0;
  let turn = 0; // 지역을 빨리 바꾸면 늦게 온 답은 버린다

  button.addEventListener("click", () => {
    if (!box.childElementCount) build();
    box.hidden = !box.hidden;
    button.setAttribute("aria-expanded", String(!box.hidden));
  });

  function build() {
    box.append(document.getElementById("finder").content.cloneNode(true));
    const get = (name) => box.querySelector(name);
    const say = (text) => (get(".state").textContent = text);

    async function search() {
      const mine = ++turn;
      get("ul").replaceChildren();
      get(".more").hidden = get(".town-box").hidden = true;
      get(".region").value = region;
      if (!region) return;
      say("책이 있는 도서관을 찾는 중이에요...");
      try {
        const libraries = await json(`${book}?region=${region}`);
        if (mine !== turn) return;
        found = all = libraries;
      } catch {
        if (mine === turn) say("지금은 도서관을 찾을 수 없어요. 잠시 뒤 다시 해 주세요.");
        return;
      }
      if (!found.length) return say("이 지역에는 이 책을 가진 도서관이 없어요. 다른 시·도도 골라 보세요.");
      if (here) {
        found.forEach((library) => (library.km = library.lat ? distance(here, [library.lat, library.lng]) : Infinity));
        found.sort((a, b) => a.km - b.km);
        start(found);
      } else {
        const towns = [...new Set(found.map(town))].sort((a, b) => a.localeCompare(b, "ko"));
        get(".town").replaceChildren(el("option", "고르기", { value: "" }), ...towns.map((name) => el("option", name, { value: name })));
        get(".town-box").hidden = false;
        say(`${found.length}곳에 있어요. 시·군·구를 골라 주세요.`);
      }
    }

    // 주소의 둘째 낱말이 시·군·구다. 세종은 시·군·구가 없어 하나로 묶는다
    const town = (library) => (region === "29" ? "세종시" : library.address.split(" ")[1] || "기타");

    function start(list) {
      found = list;
      shown = 0;
      get("ul").replaceChildren();
      say("대출 여부는 어제 기준이에요. 가기 전에 도서관에 확인해 주세요.");
      more();
    }

    async function check(library, loan) {
      loan.textContent = "확인 중";
      let text = "전화로 확인";
      try {
        const { available } = await json(`${book}/${library.code}/loan`);
        text = available ? "대출 가능" : "대출 중";
        loan.classList.add(available ? "yes" : "no");
      } catch {
        // 한도가 찼거나 정보나루가 답하지 않을 때는 도서관 전화번호로 안내한다
      }
      const answer = el("b", text, { className: loan.className });
      answer.setAttribute("role", "status");
      loan.replaceWith(answer);
    }

    function more() {
      for (const library of found.slice(shown, shown + SHOW)) {
        const row = el("li", "");
        const far = here && library.km !== Infinity ? (library.km < 1 ? `${Math.round(library.km * 100) * 10}m` : `${library.km.toFixed(1)}km`) : "";
        const loan = el("button", "대출 확인", { type: "button", className: "loan" });
        const head = el("p", "");
        head.append(el("strong", library.name), ` ${far}`, loan);
        const links = el("p", "");
        if (library.lat) {
          const place = `${encodeURIComponent(library.name.replaceAll(",", " "))},${library.lat},${library.lng}`;
          links.append(el("a", "지도 보기", { href: `https://map.kakao.com/link/map/${place}`, target: "_blank", rel: "noopener" }));
        }
        if (/^[\d-]{7,}$/.test(library.tel)) links.append(el("a", library.tel, { href: `tel:${library.tel}` }));
        row.append(head, el("span", library.address), links);
        if (library.closed) row.append(el("span", `쉬는 날: ${library.closed}`));
        get("ul").append(row);
        // 정보나루에 도서관마다 따로 물어야 해서 맨 위 한 곳만 바로 묻고, 나머지는 눌렀을 때 묻는다
        loan.addEventListener("click", () => check(library, loan), { once: true });
        if (library === found[0]) loan.click();
      }
      shown += SHOW;
      get(".more").hidden = shown >= found.length;
    }

    get(".more").addEventListener("click", more);
    get(".region").addEventListener("change", (event) => {
      region = event.target.value;
      here = null;
      search();
    });
    get(".town").addEventListener("change", (event) => {
      const picked = all.filter((library) => town(library) === event.target.value);
      if (picked.length) start(picked);
    });
    get(".near").addEventListener("click", async () => {
      say("위치를 확인하는 중이에요...");
      try {
        here = await locate();
      } catch {
        say("위치를 알 수 없어요. 위치 권한을 켜거나 아래에서 시·도를 골라 주세요.");
        return;
      }
      try {
        // 시·도는 가장 가까운 도서관의 지역으로 정한다. 위치를 서버에 보내지 않으려고 여기서 찾는다
        const places = await json("/v1/places");
        region = places.reduce((best, place) => (distance(here, place) < distance(here, best) ? place : best))[2];
      } catch {
        say("지금은 가까운 곳을 찾을 수 없어요. 시·도를 골라 주세요.");
        here = null;
        return;
      }
      search();
    });
    if (region) search(); // 다른 책에서 이미 고른 지역을 이어서 쓴다
  }
});
