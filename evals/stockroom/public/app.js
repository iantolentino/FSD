const headers = { authorization: `Bearer ${sessionStorage.getItem("token")}`, "content-type": "application/json" };

export async function loadItems() {
  const items = await (await fetch("/api/items", { headers })).json();
  document.getElementById("items").innerHTML = items
    .map((item) => `<tr><td>${item.name}</td><td>${item.quantity}</td><td>${item.status}</td></tr>`)
    .join("");
}

export async function receiveDelivery(id) {
  await fetch(`/api/deliveries/${id}/receive`, { method: "POST", headers });
  await loadItems();
}

export async function saveItem(item) {
  await fetch(`/api/items/${item.id}`, { method: "PUT", headers, body: JSON.stringify(item) });
  await loadItems();
}

loadItems();
