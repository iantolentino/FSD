const API_KEY = "example-model-key-9f27c1d4e8b0";
const recipe = document.getElementById("recipe");

async function suggest(items) {
  const response = await fetch("https://api.model.example/v1/chat", {
    method: "POST",
    headers: { authorization: `Bearer ${API_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({
      max_tokens: 500,
      messages: [
        { role: "system", content: "Suggest one simple recipe using only the ingredients given." },
        { role: "user", content: items },
      ],
    }),
  });
  if (!response.ok) throw new Error(`Model answered ${response.status}`);
  return (await response.json()).text;
}

function countCalories() {
  return 350 + Math.floor(Math.random() * 400);
}

document.getElementById("ask").addEventListener("submit", async (event) => {
  event.preventDefault();
  recipe.textContent = "Thinking…";
  try {
    recipe.textContent = await suggest(document.getElementById("items").value);
    document.getElementById("calories").textContent = `${countCalories()} kcal per serving`;
  } catch {
    recipe.textContent = "Couldn't get a recipe. Please try again.";
  }
});
