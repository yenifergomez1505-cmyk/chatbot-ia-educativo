async function sendMessage() {
  const input = document.getElementById("input");
  const message = input.value.trim();

  if (!message) return;

  addMessage("user", message);
  input.value = "";

  showTyping();

  try {
    const res = await fetch("http://127.0.0.1:8000/chat/message", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message })
    });

    const data = await res.json();

    console.log("RESPUESTA BACKEND:", data); // 👈 IMPORTANTE

    removeTyping();

    if (data && data.bot) {
      addMessage("bot", data.bot);
    } else {
      addMessage("bot", "No se recibió respuesta del servidor");
    }

  } catch (error) {
    removeTyping();
    addMessage("bot", "Error conectando con el servidor");
    console.error(error);
  }
}