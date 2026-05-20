const healthStatus = document.getElementById("healthStatus");
const modeBadge = document.getElementById("modeBadge");
const resultText = document.getElementById("resultText");
const essayForm = document.getElementById("essayForm");

async function loadHealth() {
  const response = await fetch("/api/health");
  const data = await response.json();
  healthStatus.textContent = `서버 정상 작동 중 / 생성 모드: ${data.mode}`;
  modeBadge.textContent = `mode: ${data.mode}`;
}

essayForm.addEventListener("submit", async (event) => {
  event.preventDefault();

  const formData = new FormData(essayForm);
  const payload = Object.fromEntries(formData.entries());

  resultText.textContent = "초안 생성 중...";

  const response = await fetch("/api/essay", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    resultText.textContent = "초안 생성에 실패했습니다. 입력값과 서버 설정을 확인하세요.";
    return;
  }

  const data = await response.json();
  resultText.textContent = data.draft;
  modeBadge.textContent = `mode: ${data.mode}`;
});

loadHealth().catch(() => {
  healthStatus.textContent = "서버 상태를 확인할 수 없습니다.";
});
