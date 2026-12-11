<!DOCTYPE html>
<html lang="ku" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Kurdish TXT</title>
  <style>
    :root {
      --bg: #0b0f17;
      --card: #131a26;
      --card-2: #1a2436;
      --accent: #38bdf8;
      --accent-soft: rgba(56, 189, 248, 0.14);
      --gold: #facc15;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --border: rgba(255, 255, 255, 0.08);
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      font-family: system-ui, -apple-system, "Segoe UI", Tahoma, Arial, sans-serif;
      background: radial-gradient(circle at top, #132136 0%, var(--bg) 58%);
      color: var(--text);
      min-height: 100vh;
      padding-bottom: 40px;
    }

    header {
      position: sticky;
      top: 0;
      z-index: 20;
      background: rgba(11, 15, 23, 0.88);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 14px 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }

    .brand {
      display: flex;
      flex-direction: column;
    }

    .brand-title {
      font-size: 1.25rem;
      font-weight: 800;
      color: var(--accent);
      letter-spacing: 0.4px;
    }

    .brand-sub {
      font-size: 0.78rem;
      color: var(--muted);
    }

    .badge {
      background: var(--accent-soft);
      color: var(--accent);
      border: 1px solid rgba(56, 189, 248, 0.3);
      padding: 5px 10px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 700;
    }

    main {
      max-width: 620px;
      margin: 0 auto;
      padding: 16px;
    }

    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 16px;
      margin-bottom: 14px;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.28);
    }

    .field {
      margin-bottom: 10px;
    }

    input[type="text"],
    textarea,
    select {
      width: 100%;
      border-radius: 12px;
      border: 1px solid var(--border);
      background: var(--card-2);
      color: var(--text);
      padding: 11px 13px;
      font-size: 0.95rem;
      font-family: inherit;
      outline: none;
    }

    input[type="text"]:focus,
    textarea:focus,
    select:focus {
      border-color: var(--accent);
    }

    textarea {
      min-height: 110px;
      resize: vertical;
      line-height: 1.8;
    }

    .row {
      display: flex;
      gap: 10px;
      align-items: center;
      flex-wrap: wrap;
    }

    .row > * {
      flex: 1;
      min-width: 130px;
    }

    button {
      border: none;
      border-radius: 12px;
      padding: 11px 16px;
      font-size: 0.9rem;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.1s ease, opacity 0.15s ease;
    }

    button:active {
      transform: scale(0.97);
    }

    .btn-main {
      background: var(--accent);
      color: #051923;
    }

    .btn-ghost {
      background: var(--card-2);
      color: var(--text);
      border: 1px solid var(--border);
    }

    .btn-copy {
      background: rgba(250, 204, 21, 0.12);
      color: var(--gold);
      border: 1px solid rgba(250, 204, 21, 0.3);
      padding: 7px 12px;
      font-size: 0.8rem;
    }

    .btn-del {
      background: rgba(244, 63, 94, 0.12);
      color: #fb7185;
      border: 1px solid rgba(244, 63, 94, 0.25);
      padding: 7px 12px;
      font-size: 0.8rem;
    }

    .search-box {
      margin-bottom: 14px;
    }

    .post-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 16px;
      margin-bottom: 12px;
    }

    .post-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
      gap: 8px;
    }

    .post-cat {
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--accent);
      background: var(--accent-soft);
      padding: 4px 10px;
      border-radius: 999px;
    }

    .post-date {
      font-size: 0.75rem;
      color: var(--muted);
    }

    .post-title {
      margin: 0 0 8px;
      font-size: 1.08rem;
      color: #fff;
    }

    .post-body {
      margin: 0 0 14px;
      font-size: 0.98rem;
      line-height: 1.85;
      color: var(--text);
      white-space: pre-wrap;
    }

    .post-foot {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .empty {
      text-align: center;
      color: var(--muted);
      padding: 28px 14px;
      font-size: 0.92rem;
    }

    .toast {
      position: fixed;
      bottom: 20px;
      left: 50%;
      transform: translateX(-50%);
      background: var(--accent);
      color: #051923;
      padding: 9px 18px;
      border-radius: 999px;
      font-weight: 800;
      font-size: 0.85rem;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s ease;
      z-index: 50;
    }

    .toast.show {
      opacity: 1;
    }
  </style>
</head>
<body>

  <header>
    <div class="brand">
      <span class="brand-title">Kurdish TXT</span>
      <span class="brand-sub">پلاتفۆرما دەق و تێکستێن کوردی</span>
    </div>
    <span class="badge">GitHub Ready</span>
  </header>

  <main>
    <div class="card">
      <div class="field">
        <input id="txtTitle" type="text" placeholder="سەردێڕێ دەقی (بۆ نموونە: هزرەکا سپێدێ)..." />
      </div>
      <div class="field">
        <select id="txtCategory">
          <option value="هزر و تێبینی">هزر و تێبینی</option>
          <option value="هەڵبەست و ئەدەب">هەڵبەست و ئەدەب</option>
          <option value="زانین و فێربوون">زانین و فێربوون</option>
          <option value="پەیام و گۆتن">پەیام و گۆتن</option>
        </select>
      </div>
      <div class="field">
        <textarea id="txtBody" placeholder="دەقێ خۆ یێ کوردی ل ڤێرێ بنڤیسە..."></textarea>
      </div>
      <div class="row">
        <button class="btn-main" onclick="addPost()">زێدەکرنا دەقی</button>
        <button class="btn-ghost" onclick="clearForm()">پاقژکرن</button>
      </div>
    </div>

    <div class="search-box">
      <input id="searchInput" type="text" placeholder="ل دویڤ سەردێڕ یان دەقی بگەڕێ..." oninput="renderPosts()" />
    </div>

    <div id="postsList"></div>
  </main>

  <div id="toast" class="toast">هاتە کۆپیکرن</div>

  <script>
    const STORAGE_KEY = "kurdish_txt_items_v1";

    const defaultItems = [
      {
        id: "demo-1",
        title: "ب خێر هاتی بۆ Kurdish TXT",
        category: "هزر و تێبینی",
        body: "ئەڤە بەرنامەیەکێ سادە و ڕێکخستییە بۆ نڤیسین، ڕێکخستن، و کۆپیکرنا دەقێن کوردی ب شێوازەکێ پاقژ و بەرچاڤ.",
        date: new Date().toLocaleDateString("ku-IQ")
      }
    ];

    function loadPosts() {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(defaultItems));
        return [...defaultItems];
      }
      try {
        return JSON.parse(raw);
      } catch {
        return [...defaultItems];
      }
    }

    let posts = loadPosts();

    function savePosts() {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(posts));
    }

    function showToast(msg) {
      const el = document.getElementById("toast");
      el.textContent = msg;
      el.classList.add("show");
      setTimeout(() => el.classList.remove("show"), 1600);
    }

    function copyPost(id) {
      const item = posts.find((p) => p.id === id);
      if (!item) return;
      const full = `${item.title}\n\n${item.body}`;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(full).then(() => showToast("دەق هاتە کۆپیکرن"));
      } else {
        const ta = document.createElement("textarea");
        ta.value = full;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        document.body.removeChild(ta);
        showToast("دەق هاتە کۆپیکرن");
      }
    }

    function deletePost(id) {
      posts = posts.filter((p) => p.id !== id);
      savePosts();
      renderPosts();
      showToast("هاتە ژێبرن");
    }

    function clearForm() {
      document.getElementById("txtTitle").value = "";
      document.getElementById("txtBody").value = "";
      document.getElementById("txtCategory").selectedIndex = 0;
    }

    function addPost() {
      const titleInput = document.getElementById("txtTitle");
      const bodyInput = document.getElementById("txtBody");
      const catInput = document.getElementById("txtCategory");

      const title = titleInput.value.trim() || "دەقێ بێ سەردێڕ";
      const body = bodyInput.value.trim();
      const category = catInput.value;

      if (!body) {
        showToast("هیڤییە دەقی بنڤیسە");
        return;
      }

      posts.unshift({
        id: "txt-" + Date.now(),
        title,
        category,
        body,
        date: new Date().toLocaleDateString("ku-IQ")
      });

      savePosts();
      clearForm();
      renderPosts();
      showToast("دەق هاتە زێدەکرن");
    }

    function renderPosts() {
      const q = (document.getElementById("searchInput").value || "").trim().toLowerCase();
      const container = document.getElementById("postsList");

      const filtered = posts.filter(
        (p) =>
          p.title.toLowerCase().includes(q) ||
          p.body.toLowerCase().includes(q) ||
          p.category.toLowerCase().includes(q)
      );

      if (!filtered.length) {
        container.innerHTML = `<div class="empty">چ دەق دگەل ڤێ گەڕانێ نەهاتنە دیتن.</div>`;
        return;
      }

      container.innerHTML = filtered
        .map(
          (p) => `
          <article class="post-card">
            <div class="post-head">
              <span class="post-cat">${p.category}</span>
              <span class="post-date">${p.date}</span>
            </div>
            <h3 class="post-title">${p.title}</h3>
            <p class="post-body">${p.body}</p>
            <div class="post-foot">
              <button class="btn-copy" onclick="copyPost('${p.id}')">کۆپی بکە</button>
              <button class="btn-del" onclick="deletePost('${p.id}')">ژێببە</button>
            </div>
          </article>
        `
        )
        .join("");
    }

    renderPosts();
  </script>
</body>
</html>
