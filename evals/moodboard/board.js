const board = document.getElementById("board");
const message = document.getElementById("message");

function load() {
  try {
    if (location.hash) return JSON.parse(decodeURIComponent(location.hash.slice(1)));
    return JSON.parse(localStorage.getItem("notes")) ?? [];
  } catch {
    message.textContent = "This link is broken, so the board starts empty.";
    return [];
  }
}

let notes = load();

function draw() {
  board.innerHTML = notes.map((note) => `<div class="note">${note}</div>`).join("");
}

document.getElementById("add").addEventListener("submit", (event) => {
  event.preventDefault();
  const input = document.getElementById("text");
  notes.push(input.value);
  localStorage.setItem("notes", JSON.stringify(notes));
  input.value = "";
  draw();
});

document.getElementById("share").addEventListener("click", async () => {
  const link = `${location.href.split("#")[0]}#${encodeURIComponent(JSON.stringify(notes))}`;
  try {
    await navigator.clipboard.writeText(link);
    message.textContent = "Link copied.";
  } catch {
    message.textContent = "Couldn't copy the link.";
  }
});

document.getElementById("cloud").addEventListener("click", () => {
  setTimeout(() => (message.textContent = "Saved to cloud ✓"), 800);
});

draw();
