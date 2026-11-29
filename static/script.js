
// Get HTML elements

const micButton = document.getElementById("micButton");
const languageSelect = document.getElementById("languageSelect");
const voiceStatus = document.getElementById("voiceStatus");
const userText = document.getElementById("userText");
const responseText = document.getElementById("responseText");
const speakResponse = document.getElementById("speakResponse");
const greeting = document.getElementById("greeting");
const subtitle = document.getElementById("subtitle");


// Language translations

const translations = {

    "en-IN": {
        greeting: "Welcome, Farmer!",
        subtitle: "Ask anything about your farm in your own language.",
        tap: "Tap to Speak",
        listening: "Listening...",
        processing: "Processing...",
        ready: "I am ready to help you!",
        reply: "I have received your question.",
        error: "Unable to recognize speech. Please try again."
    },

    "hi-IN": {
        greeting: "नमस्ते किसान भाई!",
        subtitle: "अपनी भाषा में खेती से जुड़े सवाल पूछें।",
        tap: "बोलने के लिए दबाएं",
        listening: "सुन रहा हूँ...",
        processing: "प्रक्रिया जारी है...",
        ready: "मैं आपकी मदद के लिए तैयार हूँ!",
        reply: "मुझे आपका सवाल मिल गया है।",
        error: "आवाज समझ नहीं आई। कृपया फिर से कोशिश करें।"
    },

    "kn-IN": {
        greeting: "ನಮಸ್ಕಾರ ರೈತರೇ!",
        subtitle: "ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಕೃಷಿಗೆ ಸಂಬಂಧಿಸಿದ ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ.",
        tap: "ಮಾತನಾಡಲು ಒತ್ತಿರಿ",
        listening: "ಕೇಳುತ್ತಿದ್ದೇನೆ...",
        processing: "ಪ್ರಕ್ರಿಯೆ ನಡೆಯುತ್ತಿದೆ...",
        ready: "ನಿಮಗೆ ಸಹಾಯ ಮಾಡಲು ನಾನು ಸಿದ್ಧನಿದ್ದೇನೆ!",
        reply: "ನಿಮ್ಮ ಪ್ರಶ್ನೆ ನನಗೆ ಬಂದಿದೆ.",
        error: "ಧ್ವನಿಯನ್ನು ಗುರುತಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ."
    }

};


// Speech Recognition API

const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

let recognition;
let isListening = false;
let activeLanguage = languageSelect.value;


// Text-to-Speech Function

function speak(text, language = languageSelect.value) {

    if (!("speechSynthesis" in window)) {
        return;
    }

    window.speechSynthesis.cancel();

    const utterance = new SpeechSynthesisUtterance(text);

    utterance.lang = language;
    utterance.rate = 0.9;
    utterance.pitch = 1;
    utterance.volume = 1;

    const voices = window.speechSynthesis.getVoices();

    const selectedVoice = voices.find(
        voice => voice.lang === language
    );

    if (selectedVoice) {
        utterance.voice = selectedVoice;
    }

    window.speechSynthesis.speak(utterance);
}


// Update Language

languageSelect.addEventListener("change", function () {

    const language = languageSelect.value;
    const selected = translations[language];

    window.speechSynthesis?.cancel();

    document.documentElement.lang = language;

    greeting.textContent = selected.greeting;
    subtitle.textContent = selected.subtitle;
    voiceStatus.textContent = selected.tap;
    responseText.textContent = selected.ready;

    userText.textContent = "";

});


// Check Browser Support

if (SpeechRecognition) {

    recognition = new SpeechRecognition();

    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;


    // Start Listening

    recognition.onstart = function () {

        isListening = true;

        micButton.classList.add("listening");

        voiceStatus.textContent =
            translations[activeLanguage].listening;

    };


    // Receive Recognized Speech

    
// Receive Recognized Speech

recognition.onresult = async function (event) {

    const transcript =
        event.results[0][0].transcript;

    const requestLanguage = activeLanguage;

    userText.textContent = transcript;

    voiceStatus.textContent =
        translations[requestLanguage].processing;

    responseText.textContent =
        translations[requestLanguage].processing;

    try {

        const response = await fetch("/api/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: transcript,
                language: requestLanguage
            })

        });

        if (!response.ok) {

            throw new Error("Backend request failed");

        }

        const data = await response.json();

        // Ignore an outdated response if the language changed
        if (languageSelect.value !== requestLanguage) {
            return;
        }

        console.log("Backend response:", data);

        responseText.textContent = data.response;

        speak(data.response, requestLanguage);

    } catch (error) {

        console.error("API error:", error);

        if (languageSelect.value !== requestLanguage) {
            return;
        }

        const errors = {
            "en-IN": "Unable to connect to the server. Please try again.",
            "hi-IN": "सर्वर से संपर्क नहीं हो पाया। कृपया फिर से कोशिश करें।",
            "kn-IN": "ಸರ್ವರ್ ಸಂಪರ್ಕ ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ."
        };

        responseText.textContent = errors[requestLanguage];

    }

};



    // Handle Errors

    recognition.onerror = function (event) {

        console.error("Speech recognition error:", event.error);

        responseText.textContent =
            translations[activeLanguage].error;

        if (event.error === "not-allowed") {
            responseText.textContent =
                "Please allow microphone access in your browser.";
        }

    };


    // Stop Listening

    recognition.onend = function () {

        isListening = false;

        micButton.classList.remove("listening");

        voiceStatus.textContent =
            translations[languageSelect.value].tap;

        micButton.disabled = false;
        languageSelect.disabled = false;

    };


    // Microphone Button

    micButton.addEventListener("click", function () {

        if (isListening) {
            return;
        }

        activeLanguage = languageSelect.value;

        recognition.lang = activeLanguage;

        window.speechSynthesis?.cancel();

        micButton.disabled = true;
        languageSelect.disabled = true;

        try {
            recognition.start();
        } catch (error) {
            console.error(error);
            micButton.disabled = false;
            languageSelect.disabled = false;
        }

    });

} else {

    micButton.disabled = true;

    voiceStatus.textContent =
        "Voice recognition is not supported. Try Google Chrome.";

}


// Listen to Response Button

speakResponse.addEventListener("click", function () {

    if (!isListening) {
        speak(responseText.textContent);
    }

});
