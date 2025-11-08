const form = document.getElementById('chat-form');
const input = document.getElementById('message-input');
const chatBox = document.getElementById('chat-box');

function appendMessage(text, cls){
  const el = document.createElement('div');
  el.className = cls;
  el.textContent = text;
  chatBox.appendChild(el);
  chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage(){
  const message = input.value.trim();
  if(!message) return;
  appendMessage(message, 'user-msg');
  input.value = '';

  try{
    const res = await fetch('/chat', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({message})
    });
    const data = await res.json();
    appendMessage(data.reply, 'bot-msg');
  }catch(e){
    appendMessage('Error: could not reach server. Make sure the Flask server is running.', 'bot-msg');
  }
}

form.addEventListener('submit', sendMessage);
input.addEventListener('keydown', (e)=>{
  if(e.key === 'Enter') sendMessage();
});