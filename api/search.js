export default async function handler(req, res) {
  if (req.method !== "GET") return res.status(405).json({ error: "Méthode non autorisée." });
  const key = process.env.BRAVE_SEARCH_API_KEY;
  if (!key) return res.status(503).json({ error: "Le moteur de recherche STARK doit être activé : ajoute BRAVE_SEARCH_API_KEY dans les variables d'environnement Vercel." });
  const q = String(req.query?.q || "").trim().slice(0, 300);
  if (!q) return res.status(400).json({ error: "Saisis une recherche." });
  try {
    const response = await fetch("https://api.search.brave.com/res/v1/web/search?q=" + encodeURIComponent(q) + "&count=10&country=bf&search_lang=fr", {
      headers: { "Accept": "application/json", "X-Subscription-Token": key }
    });
    const data = await response.json();
    if (!response.ok) return res.status(response.status).json({ error: data?.message || "Le fournisseur de recherche a refusé la requête." });
    const results = (data.web?.results || []).map(x => ({
      title: x.title || "",
      url: x.url || "",
      displayUrl: x.profile?.long_name || x.meta_url?.hostname || x.url || "",
      description: x.description || ""
    })).filter(x => x.url);
    return res.status(200).json({ query: q, results });
  } catch {
    return res.status(500).json({ error: "Impossible de contacter le moteur de recherche. Réessaie." });
  }
}