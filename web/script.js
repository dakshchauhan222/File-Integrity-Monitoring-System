async function loadLogs() {
  const res = await fetch("/api/logs");
  const logs = await res.json();
  const logBox = document.getElementById("log-box");
  logBox.textContent = logs.join("");
  logBox.scrollTop = logBox.scrollHeight;
}

async function loadFiles() {
  const res = await fetch("/api/files");
  const files = await res.json();
  const tbody = document.getElementById("file-table");
  tbody.innerHTML = "";
  files.forEach(file => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${file.path}</td>
      <td>${file.sha256}</td>
      <td>${file.hmac}</td>
    `;
    tbody.appendChild(row);
  });
}

function refreshAll() {
  loadLogs();
  loadFiles();
}

setInterval(refreshAll, 3000); // refresh every 3 seconds
refreshAll();
