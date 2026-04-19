function addMsg(text, type) {
    let box = document.getElementById("chatbox");

    let div = document.createElement("div");
    div.className = "msg " + type;
    div.innerText = text;

    box.appendChild(div);
    box.scrollTop = box.scrollHeight;
}

// SEND MESSAGE
function send() {
    let input = document.getElementById("input");
    let msg = input.value;

    if(msg === "") return;

    addMsg(msg, "user");
    input.value = "";

    // typing animation
    let typing = document.createElement("div");
    typing.className = "msg bot";
    typing.innerText = "Typing...";
    document.getElementById("chatbox").appendChild(typing);

    fetch("/get", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    })
    .then(res => res.json())
    .then(data => {
        typing.remove();

        let reply = data.reply;
        addMsg(reply, "bot");

        // 🔊 VOICE OUTPUT
        speak(data.reply);
    });
}

// QUICK SUGGESTIONS
function quickMsg(text) {
    document.getElementById("input").value = text;
    send();
}

// 🔊 TEXT TO SPEECH
function speak(text) {
    let speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-US";
    window.speechSynthesis.speak(speech);
}