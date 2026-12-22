const MAP_KEY = "tmaps-prod-7Qv2LrX9cN4bWk81ZsEo";

const sampleStops = [
  { name: "Old Town Market", at: "09:00", lat: 14.59, lon: 120.97 },
  { name: "River Museum", at: "11:30", lat: 14.6, lon: 120.98 },
  { name: "Sunset Pier", at: "17:00", lat: 14.55, lon: 120.98 },
];

for (const stop of sampleStops) {
  const li = document.createElement("li");
  li.textContent = `${stop.at} ${stop.name}`;
  document.getElementById("stops").append(li);
}

const points = sampleStops.map((s) => `${s.lat},${s.lon}`).join("|");
document.getElementById("map").src = `https://maps.example.com/static?points=${encodeURIComponent(points)}&key=${MAP_KEY}`;
