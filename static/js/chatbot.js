const input = document.getElementById("chatInput");
const sendBtn = document.getElementById("sendBtn");
const chatWindow = document.getElementById("chatWindow");

function addMessage(text, sender) {

    const div = document.createElement("div");

    div.className = sender === "user"
        ? "user-message"
        : "bot-message";

    div.innerHTML = text;

    chatWindow.appendChild(div);

    chatWindow.scrollTop = chatWindow.scrollHeight;
}

async function sendMessage() {

    const message = input.value.trim();

    if (message === "") return;

    // User message
    addMessage("🧑 " + message, "user");

    input.value = "";

    // Disable button while waiting
    sendBtn.disabled = true;

    // Thinking message
    addMessage("🤖 <i>Thinking...</i>", "bot");

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        // Remove Thinking...
        chatWindow.lastElementChild.remove();

        if (!response.ok) {
            throw new Error("Server Error (" + response.status + ")");
        }

        const data = await response.json();

        addMessage("🤖 " + data.reply, "bot");

    }
    catch (error) {

        // Remove Thinking...
        if (chatWindow.lastElementChild) {
            chatWindow.lastElementChild.remove();
        }

        addMessage(
            "❌ Unable to contact ResQAI AI.<br><small>" +
            error.message +
            "</small>",
            "bot"
        );

        console.error(error);

    }
    finally {

        sendBtn.disabled = false;
        input.focus();

    }

}

// Send button
sendBtn.addEventListener("click", sendMessage);

// Press Enter
input.addEventListener("keydown", function (e) {

    if (e.key === "Enter") {

        e.preventDefault();

        sendMessage();

    }

});