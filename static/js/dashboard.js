const chatWindow = document.getElementById('chatWindow');
const chatInput = document.getElementById('chatInput');

function addBubble(text, cls){
  const div = document.createElement('div');
  div.className = 'chat-bubble ' + cls;
  div.innerText = text;
  chatWindow.appendChild(div);
  chatWindow.scrollTop = chatWindow.scrollHeight;
  return div;
}

addBubble("Hi! I'm the ResQAI Emergency Assistant. Ask me about flood, fire, or earthquake safety.", "chat-bot");

function sendMessage(){
  const msg = chatInput.value.trim();
  if(!msg) return;
  addBubble(msg, "chat-user");
  chatInput.value = "";
  const typingBubble = addBubble("● ● ●", "chat-bot");
  fetch('/api/chat', {
    method: 'POST', headers: {'Content-Type':'application/json'},
    body: JSON.stringify({message: msg})
  }).then(r => r.json()).then(data => {
    typingBubble.remove();
    addBubble(data.reply, "chat-bot");
  });
}

chatInput.addEventListener("keypress", function(e){
  if(e.key === "Enter") sendMessage();
});