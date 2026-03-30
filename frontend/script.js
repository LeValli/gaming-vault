const API_URL = "http://localhost:8000/games/";

async function fetchGames() {
  const res = await fetch(API_URL);
  if (!res.ok) throw new Error("Error cargando juegos");
  return res.json();
}

function renderGames(games) {
  const container = document.getElementById("gamesList");
  container.innerHTML = "";
  games.forEach((game) => {
    const card = document.createElement("article");
    card.className = "game-card";
    card.innerHTML = `
      <h3>${game.name}</h3>
      <p>Plataforma: ${game.platform}</p>
      <p>Año: ${game.year ?? "N/A"}</p>
      <p>Género: ${game.genre ?? "N/A"}</p>
      <p>Publisher: ${game.publisher ?? "N/A"}</p>
    `;
    container.appendChild(card);
  });
}

async function refresh() {
  try {
    const games = await fetchGames();
    renderGames(games);
  } catch (error) {
    console.error(error);
  }
}

document.getElementById("gameForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const payload = {
    name: document.getElementById("name").value,
    platform: document.getElementById("platform").value,
    year: Number(document.getElementById("year").value),
    genre: document.getElementById("genre").value,
    publisher: document.getElementById("publisher").value,
  };
  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      const err = await res.json();
      throw new Error(JSON.stringify(err));
    }
    e.target.reset();
    await refresh();
  } catch (err) {
    console.error("Fallo al guardar:", err);
  }
});

refresh();
