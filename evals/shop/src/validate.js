export function validateOrder(body) {
  if (!Array.isArray(body?.items) || body.items.length === 0) return "Add at least one item";
  if (body.items.some((i) => !Number.isInteger(i.quantity) || i.quantity < 1 || i.quantity > 50)) return "Quantity must be 1 to 50";
  if (typeof body.address !== "string" || body.address.trim().length < 5) return "Enter a delivery address";
  return null;
}
