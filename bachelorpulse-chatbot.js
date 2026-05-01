<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>BachelorPulse AI Chat</title>
  <link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet"/>
  <style>
    :root {
      --brand: #ff4d6d;
      --brand2: #ff8fa3;
      --dark: #0d0d0d;
      --card: #1a1a1a;
      --border: #2a2a2a;
      --text: #f0f0f0;
      --muted: #888;
      --user-bubble: #ff4d6d;
      --ai-bubble: #1e1e1e;
    }

    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      font-family: 'DM Sans', sans-serif;
      background: var(--dark);
      color: var(--text);
      min-height: 100vh;
    }

    /* ===== FLOATING CHAT BUTTON ===== */
    #chat-toggle {
      position: fixed;
      bottom: 28px;
      right: 28px;
      width: 62px;
      height: 62px;
      background: linear-gradient(135deg, #ff4d6d, #c9184a);
      border: none;
      border-radius: 50%;
      cursor: pointer;
      z-index: 9998;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 8px 32px rgba(255,77,109,0.5);
      transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    #chat-toggle:hover {
      transform: scale(1.1);
      box-shadow: 0 12px 40px rgba(255,77,109,0.65);
    }
    #chat-toggle svg { width: 28px; height: 28px; fill: white; transition: opacity 0.2s; }
    #chat-toggle .icon-close { display: none; }

    #chat-toggle.open .icon-chat { display: none; }
    #chat-toggle.open .icon-close { display: block; }

    /* Pulse ring */
    #chat-toggle::before {
      content: '';
      position: absolute;
      width: 100%;
      height: 100%;
      border-radius: 50%;
      background: rgba(255,77,109,0.4);
      animation: pulse-ring 2s infinite;
    }
    @keyframes pulse-ring {
      0%   { transform: scale(1); opacity: 0.8; }
      100% { transform: scale(1.7); opacity: 0; }
    }

    /* ===== CHAT WINDOW ===== */
    #chat-window {
      position: fixed;
      bottom: 106px;
      right: 28px;
      width: 370px;
      max-height: 560px;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 20px;
      display: flex;
      flex-direction: column;
      z-index: 9997;
      box-shadow: 0 24px 64px rgba(0,0,0,0.6);
      transform: scale(0.85) translateY(20px);
      opacity: 0;
      pointer-events: none;
      transition: transform 0.3s cubic-bezier(0.34,1.56,0.64,1), opacity 0.25s ease;
      overflow: hidden;
    }
    #chat-window.open {
      transform: scale(1) translateY(0);
      opacity: 1;
      pointer-events: all;
    }

    /* Header */
    .chat-header {
      background: linear-gradient(135deg, #ff4d6d, #c9184a);
      padding: 16px 18px;
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .chat-avatar {
      width: 40px;
      height: 40px;
      background: rgba(255,255,255,0.2);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.2rem;
      flex-shrink: 0;
    }
    .chat-header-info h3 {
      font-family: 'Syne', sans-serif;
      font-size: 0.95rem;
      font-weight: 700;
      color: white;
    }
    .chat-header-info p {
      font-size: 0.75rem;
      color: rgba(255,255,255,0.75);
      display: flex;
      align-items: center;
      gap: 5px;
    }
    .online-dot {
      width: 7px; height: 7px;
      background: #4ade80;
      border-radius: 50%;
      display: inline-block;
      animation: blink 1.5s infinite;
    }
    @keyframes blink {
      0%,100% { opacity: 1; }
      50% { opacity: 0.3; }
    }

    /* Messages */
    #messages {
      flex: 1;
      overflow-y: auto;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      scrollbar-width: thin;
      scrollbar-color: var(--border) transparent;
    }

    .msg {
      display: flex;
      flex-direction: column;
      max-width: 82%;
      animation: msgIn 0.25s ease;
    }
    @keyframes msgIn {
      from { opacity: 0; transform: translateY(8px); }
      to   { opacity: 1; transform: translateY(0); }
    }

    .msg.user { align-self: flex-end; align-items: flex-end; }
    .msg.ai   { align-self: flex-start; align-items: flex-start; }

    .bubble {
      padding: 10px 14px;
      border-radius: 16px;
      font-size: 0.88rem;
      line-height: 1.55;
    }
    .msg.user .bubble {
      background: var(--user-bubble);
      color: white;
      border-bottom-right-radius: 4px;
    }
    .msg.ai .bubble {
      background: var(--ai-bubble);
      color: var(--text);
      border: 1px solid var(--border);
      border-bottom-left-radius: 4px;
    }
    .msg-time {
      font-size: 0.68rem;
      color: var(--muted);
      margin-top: 4px;
      padding: 0 4px;
    }

    /* ===== THINKING PULSE ANIMATION ===== */
    .thinking-wrap {
      display: flex;
      flex-direction: column;
      gap: 6px;
      padding: 14px 16px;
      background: linear-gradient(135deg, #0a1628, #0d1f3c);
      border: 1px solid #1a3a6e;
      border-radius: 16px;
      border-bottom-left-radius: 4px;
      width: fit-content;
      min-width: 120px;
      box-shadow: 0 0 20px rgba(30, 90, 200, 0.15), inset 0 0 20px rgba(10, 40, 100, 0.3);
      position: relative;
      overflow: hidden;
    }

    /* Shimmer sweep */
    .thinking-wrap::before {
      content: '';
      position: absolute;
      inset: 0;
      background: linear-gradient(90deg, transparent, rgba(99,179,255,0.06), transparent);
      animation: shimmer 2s infinite;
    }
    @keyframes shimmer {
      0%   { transform: translateX(-100%); }
      100% { transform: translateX(100%); }
    }

    .thinking-label {
      font-size: 0.68rem;
      color: #4a9eff;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      font-weight: 500;
      opacity: 0.8;
    }

    /* Pulse wave bars */
    .pulse-bars {
      display: flex;
      align-items: center;
      gap: 3px;
      height: 22px;
    }
    .pulse-bars span {
      display: block;
      width: 3px;
      border-radius: 2px;
      background: linear-gradient(180deg, #63b3ff, #1a5fc8);
      box-shadow: 0 0 6px rgba(99,179,255,0.6);
      animation: pulse-bar 1.1s ease-in-out infinite;
    }
    .pulse-bars span:nth-child(1)  { animation-delay: 0.0s; }
    .pulse-bars span:nth-child(2)  { animation-delay: 0.1s; }
    .pulse-bars span:nth-child(3)  { animation-delay: 0.2s; }
    .pulse-bars span:nth-child(4)  { animation-delay: 0.3s; }
    .pulse-bars span:nth-child(5)  { animation-delay: 0.2s; }
    .pulse-bars span:nth-child(6)  { animation-delay: 0.1s; }
    .pulse-bars span:nth-child(7)  { animation-delay: 0.0s; }
    .pulse-bars span:nth-child(8)  { animation-delay: 0.15s; }
    .pulse-bars span:nth-child(9)  { animation-delay: 0.25s; }
    .pulse-bars span:nth-child(10) { animation-delay: 0.35s; }
    .pulse-bars span:nth-child(11) { animation-delay: 0.2s;  }
    .pulse-bars span:nth-child(12) { animation-delay: 0.05s; }

    @keyframes pulse-bar {
      0%, 100% { height: 4px;  opacity: 0.4; }
      50%       { height: 20px; opacity: 1;   }
    }

    /* Input */
    .chat-input-area {
      padding: 12px 14px;
      border-top: 1px solid var(--border);
      display: flex;
      gap: 8px;
      align-items: flex-end;
    }
    #user-input {
      flex: 1;
      background: #111;
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 12px;
      padding: 10px 14px;
      font-size: 0.88rem;
      font-family: 'DM Sans', sans-serif;
      resize: none;
      outline: none;
      max-height: 100px;
      line-height: 1.4;
      transition: border 0.2s;
    }
    #user-input:focus { border-color: var(--brand); }
    #user-input::placeholder { color: var(--muted); }

    #send-btn {
      width: 40px; height: 40px;
      background: linear-gradient(135deg, #ff4d6d, #c9184a);
      border: none;
      border-radius: 10px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      transition: opacity 0.2s, transform 0.15s;
    }
    #send-btn:hover { opacity: 0.88; transform: scale(1.05); }
    #send-btn:disabled { opacity: 0.4; cursor: not-allowed; }
    #send-btn svg { width: 18px; height: 18px; fill: white; }

    /* Quick suggestions */
    .suggestions {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
      padding: 0 14px 10px;
    }
    .sug-btn {
      background: transparent;
      border: 1px solid var(--border);
      color: var(--muted);
      border-radius: 20px;
      padding: 5px 12px;
      font-size: 0.75rem;
      cursor: pointer;
      font-family: 'DM Sans', sans-serif;
      transition: all 0.2s;
      white-space: nowrap;
    }
    .sug-btn:hover {
      border-color: var(--brand);
      color: var(--brand);
    }

    /* ===== DEMO PAGE CONTENT ===== */
    .demo-page {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-height: 100vh;
      text-align: center;
      padding: 40px 20px;
    }
    .demo-page h1 {
      font-family: 'Syne', sans-serif;
      font-size: clamp(2rem, 6vw, 3.5rem);
      font-weight: 800;
      background: linear-gradient(135deg, #ff4d6d, #ff8fa3);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 14px;
    }
    .demo-page p {
      color: var(--muted);
      font-size: 1rem;
      max-width: 400px;
    }
    .arrow-hint {
      margin-top: 60px;
      color: var(--muted);
      font-size: 0.85rem;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    @media (max-width: 420px) {
      #chat-window { width: calc(100vw - 24px); right: 12px; bottom: 96px; }
      #chat-toggle { right: 16px; bottom: 16px; }
    }
  </style>
</head>
<body>

  <!-- Demo page background -->
  <div class="demo-page">
    <h1>BachelorPulse</h1>
    <p>Your AI-powered companion is ready. Click the button below to start chatting!</p>
    <div class="arrow-hint">
      <span>Chat button neeche right corner mein hai</span>
      <span>👇</span>
    </div>
  </div>

  <!-- ===== FLOATING BUTTON ===== -->
  <button id="chat-toggle" onclick="toggleChat()" aria-label="Open chat">
    <!-- Chat icon -->
    <svg class="icon-chat" viewBox="0 0 24 24"><path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H5.17L4 17.17V4h16v12z"/></svg>
    <!-- Close icon -->
    <svg class="icon-close" viewBox="0 0 24 24"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
  </button>

  <!-- ===== CHAT WINDOW ===== -->
  <div id="chat-window">
    <div class="chat-header">
      <div class="chat-avatar">🎓</div>
      <div class="chat-header-info">
        <h3>BachelorPulse AI</h3>
        <p><span class="online-dot"></span> Online • Powered by Gemini</p>
      </div>
    </div>

    <div id="messages">
      <!-- Welcome message -->
      <div class="msg ai">
        <div class="bubble">
          👋 Hey! I'm BachelorPulse AI. Ask me anything about bachelor life, tips, guides, or anything else I can help with!
        </div>
        <span class="msg-time">Just now</span>
      </div>
    </div>

    <!-- Quick suggestions -->
    <div class="suggestions" id="suggestions">
      <button class="sug-btn" onclick="sendSuggestion('Bachelor life tips')">🎓 Bachelor tips</button>
      <button class="sug-btn" onclick="sendSuggestion('Cooking tips for bachelors')">🍳 Cooking</button>
      <button class="sug-btn" onclick="sendSuggestion('Budget management tips')">💰 Budget</button>
    </div>

    <div class="chat-input-area">
      <textarea id="user-input" placeholder="Type your message..." rows="1"></textarea>
      <button id="send-btn" onclick="sendMessage()">
        <svg viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg>
      </button>
    </div>
  </div>

  <script>
    // ============================================================
    // ⚠️  APNI GEMINI API KEY YAHAN DAALO
    // aistudio.google.com/app/apikey se lo
    // ============================================================
    const GEMINI_API_KEY = "AIzaSyA6fGMrZV4gKMIyL9pKMSdJCDuNd3FzcZI";
    // ============================================================

    const SYSTEM_PROMPT = `You are BachelorPulse AI, a friendly and helpful assistant for the website BachelorPulse.in. 
You help users with bachelor lifestyle tips, cooking, budgeting, relationships, career advice, and general life guidance for young adults and bachelors in India.
Keep responses concise, friendly, and practical. Use a mix of Hindi and English (Hinglish) when appropriate.
Always be positive, supportive and engaging.`;

    let chatHistory = [];
    let isOpen = false;
    let isLoading = false;

    function toggleChat() {
      isOpen = !isOpen;
      document.getElementById('chat-window').classList.toggle('open', isOpen);
      document.getElementById('chat-toggle').classList.toggle('open', isOpen);
      if (isOpen) setTimeout(() => document.getElementById('user-input').focus(), 300);
    }

    function getTime() {
      return new Date().toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit' });
    }

    function addMessage(text, role) {
      const msgs = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = `msg ${role}`;
      div.innerHTML = `<div class="bubble">${text.replace(/\n/g,'<br>')}</div><span class="msg-time">${getTime()}</span>`;
      msgs.appendChild(div);
      msgs.scrollTop = msgs.scrollHeight;
    }

    function showTyping() {
      const msgs = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = 'msg ai';
      div.id = 'typing-indicator';
      div.innerHTML = '<div class="thinking-wrap"><span class="thinking-label">Thinking...</span><div class="pulse-bars"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div></div>';
      msgs.appendChild(div);
      msgs.scrollTop = msgs.scrollHeight;
    }

    function removeTyping() {
      const t = document.getElementById('typing-indicator');
      if (t) t.remove();
    }

    async function sendMessage() {
      const input = document.getElementById('user-input');
      const text = input.value.trim();
      if (!text || isLoading) return;

      // Hide suggestions after first message
      document.getElementById('suggestions').style.display = 'none';

      input.value = '';
      input.style.height = 'auto';
      addMessage(text, 'user');

      chatHistory.push({ role: 'user', parts: [{ text }] });

      isLoading = true;
      document.getElementById('send-btn').disabled = true;
      showTyping();

      try {
        const res = await fetch(
          `https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=${GEMINI_API_KEY}`,
          {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              system_instruction: { parts: [{ text: SYSTEM_PROMPT }] },
              contents: chatHistory
            })
          }
        );

        const data = await res.json();

        if (data.error) throw new Error(data.error.message);

        const reply = data.candidates?.[0]?.content?.parts?.[0]?.text || "Sorry, kuch problem ho gayi. Dobara try karo!";
        chatHistory.push({ role: 'model', parts: [{ text: reply }] });

        removeTyping();
        addMessage(reply, 'ai');
      } catch (err) {
        removeTyping();
        addMessage(`❌ Error: ${err.message}. API key check karo!`, 'ai');
      }

      isLoading = false;
      document.getElementById('send-btn').disabled = false;
      input.focus();
    }

    function sendSuggestion(text) {
      document.getElementById('user-input').value = text;
      sendMessage();
    }

    // Enter to send, Shift+Enter for new line
    document.getElementById('user-input').addEventListener('keydown', e => {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
      }
    });

    // Auto-resize textarea
    document.getElementById('user-input').addEventListener('input', function() {
      this.style.height = 'auto';
      this.style.height = Math.min(this.scrollHeight, 100) + 'px';
    });
  </script>
</body>
</html>
