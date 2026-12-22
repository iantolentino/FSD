export async function sendTickets(order) {
  const response = await fetch(process.env.MAIL_URL, {
    method: "POST",
    headers: { authorization: `Bearer ${process.env.MAIL_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({ template: "tickets", orderId: order.id }),
    signal: AbortSignal.timeout(10_000),
  });
  if (!response.ok) throw new Error(`Mail service answered ${response.status}`);
}
