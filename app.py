from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Dzaki Brutal Mode 💖</title>

<style>
body {
    margin:0;
    height:100vh;
    overflow:hidden;
    font-family: Arial, sans-serif;
    text-align:center;
    background: linear-gradient(135deg, #ff4b6e, #ff9a9e);
}

.container {
    margin-top:120px;
    color:white;
}

h1 {
    font-size:28px;
    animation: pulse 1.5s infinite;
}

@keyframes pulse {
    0% {transform:scale(1);}
    50% {transform:scale(1.1);}
    100% {transform:scale(1);}
}

button {
    padding:15px 30px;
    margin:15px;
    font-size:18px;
    border-radius:25px;
    border:none;
    cursor:pointer;
    transition:0.3s;
}

#yes {
    background:white;
    color:#ff4b6e;
}

#no {
    background:black;
    color:white;
}

button:hover {
    transform:scale(1.2);
}

.heart {
    position:absolute;
    font-size:20px;
    animation: fall 4s linear infinite;
}

@keyframes fall {
    0% {transform:translateY(-10px);}
    100% {transform:translateY(100vh);}
}
</style>
</head>

<body>

<div class="container">
    <h1>Apakah kamu mau menjadi my girlfriend? 💕</h1>
    <button id="yes">MAU ❤️</button>
    <button id="no">TIDAK 🙈</button>
    <br><br>
    <button onclick="playSong()">Putar Lagu Juicy Luicy 🎵</button>
</div>

<script>

function playSong(){
    window.open("https://www.youtube.com/results?search_query=Juicy+Luicy+Lantas");
}

document.getElementById("yes").onclick = function() {
    alert("SEKARANG KAMU RESMI JADI PACARKU 😍🔥");
    navigator.vibrate(500);
    for(let i=0;i<50;i++){
        createHeart();
    }
}

let noBtn = document.getElementById("no");
noBtn.addEventListener("mouseover", function() {
    let x = Math.random() * (window.innerWidth - 100);
    let y = Math.random() * (window.innerHeight - 50);
    noBtn.style.position = "absolute";
    noBtn.style.left = x + "px";
    noBtn.style.top = y + "px";
});

function createHeart() {
    let heart = document.createElement("div");
    heart.classList.add("heart");
    heart.innerHTML = "💖";
    heart.style.left = Math.random() * window.innerWidth + "px";
    heart.style.top = "-20px";
    document.body.appendChild(heart);

    setTimeout(() => {
        heart.remove();
    }, 4000);
}

setInterval(createHeart, 300);

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)