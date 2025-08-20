const output = document.getElementById("output");
const startButton = document.getElementById("startButton");

let finalTranscript = "";
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

const recognition = new SpeechRecognition();
recognition.lang = "en-US";
recognition.interimResults = true;

startButton.addEventListener('click', () => {
    finalTranscript = '';
    output.textContent = '';
    recognition.start();
    startButton.textContent = 'Listening...';
});

recognition.addEventListener('result', (e) => {
    let transcript = Array.from(e.results)
        .map(result => result[0].transcript)
        .join('');

    output.textContent = transcript; // Show live transcript

    if (e.results[0].isFinal) {
        finalTranscript = transcript;
    }
});

recognition.addEventListener('end', () => {
    startButton.textContent = 'Start Listening';
});

document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        recognition.stop();
        startButton.textContent = 'Start Listening';
    }
});
