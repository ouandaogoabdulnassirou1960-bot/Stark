export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).json({ error: "Méthode non autorisée." });
  const key = process.env.OPENAI_API_KEY;
  if (!key) return res.status(503).json({ error: "Le chat IA n'est pas encore activé : ajoute OPENAI_API_KEY dans les variables d'environnement Vercel." });
  try {
    const messages = Array.isArray(req.body?.messages) ? req.body.messages.slice(-20) : [];
    const input = messages.map((m) => ({
      role: m.role === "user" ? "user" : "assistant",
      content: String(m.content || "").slice(0, 8000)
    }));
    if (!input.length || input[input.length - 1].role !== "user") return res.status(400).json({ error: "Écris d'abord un message." });
    const response = await fetch("https://api.openai.com/v1/responses", {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
      body: JSON.stringify({
        model: "gpt-5.6",
        instructions: "Tu es STARK, assistant intelligent et compagnon d'apprentissage. Réponds en français clair et simple. Pour les sujets pédagogiques, explique étape par étape et propose un petit exercice. Réponds de façon utile et concise.",
        input,
        max_output_tokens: 1200
      })
    });
    const data = await response.json();
    if (!response.ok) return res.status(response.status).json({ error: data?.error?.message || "La requête IA a échoué." });
    const answer = (data.output || []).flatMap(x => x.content || []).filter(x => x.type === "output_text").map(x => x.text).join("\n");
    return res.status(200).json({ answer: answer || "Je n'ai pas pu générer de réponse." });
  } catch {
    return res.status(500).json({ error: "Erreur inattendue. Réessaie." });
  }
}