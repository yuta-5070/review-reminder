const button = document.getElementById("showButton");
button.addEventListener("click", showReviewList);

async function showReviewList() {
    const result = document.getElementById("result");
    result.style.display = "";
    const response = await fetch("/api/reviews/today");
    const records = await response.json();

    result.replaceChildren();
    if (records.length === 0) {
        result.textContent = "今日の復習はありません";
        return;
    }
    for (const record of records) {
        const img = document.createElement("img");
        const correct = document.createElement("button");
        const wrong = document.createElement("button"); 
        correct.className = "correct-button";
        wrong.className = "wrong-button";
        img.src = "/uploads/" + encodeURIComponent(record.filename);
        img.alt = "復習する問題";
        img.style.maxWidth = "100%";
        correct.textContent = "正解";
        wrong.textContent = "不正解";
        result.appendChild(img);

        correct.addEventListener("click", () => {
          sendAnswer(record.filename, true);
       });

        wrong.addEventListener("click", () => {
          sendAnswer(record.filename, false);
        });

        result.appendChild(correct);
        result.appendChild(wrong);
    }
}

async function sendAnswer(filename, answer) {
    const response = await fetch("/api/reviews/answer", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            filename: filename,
            answer: answer
        })
    });

    if (response.ok) {
        showReviewList();
    } else {
        console.log("保存に失敗しました");
    }
}

const hidebutton = document.getElementById("hideButton");
hidebutton.addEventListener("click", hideReviewList);

function hideReviewList() {
    const result = document.getElementById("result");
    result.style.display = "none";
}
