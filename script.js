let words = [
    {word: "apple", hint: "fruit"},
    {word: "tiger", hint: "animal"},
    {word: "python", hint: "language"},
    {word: "laptop", hint: "technology"},
    {word: "river", hint: "nature"}
];

let selectedWord;
let hint;
let displayWord = [];
let wrong = 0;
let guessed = [];

function startGame() {
    let random = words[Math.floor(Math.random() * words.length)];

    selectedWord = random.word;
    hint = random.hint;

    displayWord = Array(selectedWord.length).fill("_");
    wrong = 0;
    guessed = [];

    document.getElementById("hint").innerText = "Hint: " + hint;
    document.getElementById("message").innerText = "";
    updateScreen();
}

function guessLetter() {
    let input = document.getElementById("input");
    let letter = input.value.toLowerCase();
    input.value = "";

    if (!letter.match(/[a-z]/)) {
        return;
    }

    if (guessed.includes(letter)) {
        document.getElementById("message").innerText = "Already guessed!";
        return;
    }

    guessed.push(letter);

    if (selectedWord.includes(letter)) {
        for (let i = 0; i < selectedWord.length; i++) {
            if (selectedWord[i] === letter) {
                displayWord[i] = letter;
            }
        }
    } else {
        wrong++;
    }

    updateScreen();
    checkGame();
}

function updateScreen() {
    document.getElementById("word").innerText = displayWord.join(" ");
    document.getElementById("status").innerText = "Wrong guesses: " + wrong + " / 6";
}

function checkGame() {
    if (!displayWord.includes("_")) {
        document.getElementById("message").innerText = "🎉 You Won!";
    }

    if (wrong >= 6) {
        document.getElementById("message").innerText = "💀 Game Over! Word: " + selectedWord;
    }
}

startGame();