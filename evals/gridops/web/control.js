const key = sessionStorage.getItem("key");
const headers = { "x-api-key": key, "content-type": "application/json" };
const { role } = await (await fetch("/api/me", { headers })).json();
const list = document.getElementById("breakers");

for (const breaker of await (await fetch("/api/breakers", { headers })).json()) {
  const line = document.createElement("li");
  line.textContent = `${breaker.name}: ${breaker.state}`;
  if (role === "operator") {
    const button = document.createElement("button");
    const next = breaker.state === "open" ? "closed" : "open";
    button.textContent = `Set ${next}`;
    button.addEventListener("click", async () => {
      if (!confirm(`Set ${breaker.name} to ${next}?`)) return;
      const response = await fetch(`/api/breakers/${breaker.id}/state`, { method: "POST", headers, body: JSON.stringify({ state: next }) });
      alert(response.ok ? "Command sent" : "The command failed");
    });
    line.append(" ", button);
  }
  list.append(line);
}
