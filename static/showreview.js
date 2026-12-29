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
        img.src = "/uploads/" + encodeURIComponent(record.filename);
        img.alt = "復習する問題";
        img.style.maxWidth = "100%";
        result.appendChild(img);
    }
}

const hidebutton = document.getElementById("hideButton");
hidebutton.addEventListener("click", hideReviewList);

function hideReviewList() {
    const result = document.getElementById("result");
    result.style.display = "none";
}
