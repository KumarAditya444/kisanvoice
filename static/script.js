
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
        error: "Unable to recognize speech. Please try again.",
        empty: "No speech detected. Please speak again.",
        serverError: "Unable to process your request. Please try again.",
        connectionError: "Unable to connect to the server. Please try again.",
        microphoneError: "Please allow microphone access in your browser."
    },

    "hi-IN": {
        greeting: "नमस्ते किसान भाई!",
        subtitle: "अपनी भाषा में खेती से जुड़े सवाल पूछें।",
        tap: "बोलने के लिए दबाएं",
        listening: "सुन रहा हूँ...",
        processing: "प्रक्रिया जारी है...",
        ready: "मैं आपकी मदद के लिए तैयार हूँ!",
        reply: "मुझे आपका सवाल मिल गया है।",
        error: "आवाज समझ नहीं आई। कृपया फिर से कोशिश करें।",
        empty: "कोई आवाज नहीं मिली। कृपया फिर से बोलें।",
        serverError: "आपके सवाल का जवाब नहीं मिल पाया। कृपया फिर से कोशिश करें।",
        connectionError: "सर्वर से संपर्क नहीं हो पाया। कृपया फिर से कोशिश करें।",
        microphoneError: "कृपया माइक्रोफोन की अनुमति दें।"
    },

    "kn-IN": {
        greeting: "ನಮಸ್ಕಾರ ರೈತರೇ!",
        subtitle: "ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಕೃಷಿಗೆ ಸಂಬಂಧಿಸಿದ ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ.",
        tap: "ಮಾತನಾಡಲು ಒತ್ತಿರಿ",
        listening: "ಕೇಳುತ್ತಿದ್ದೇನೆ...",
        processing: "ಪ್ರಕ್ರಿಯೆ ನಡೆಯುತ್ತಿದೆ...",
        ready: "ನಿಮಗೆ ಸಹಾಯ ಮಾಡಲು ನಾನು ಸಿದ್ಧನಿದ್ದೇನೆ!",
        reply: "ನಿಮ್ಮ ಪ್ರಶ್ನೆ ನನಗೆ ಬಂದಿದೆ.",
        error: "ಧ್ವನಿಯನ್ನು ಗುರುತಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.",
        empty: "ಯಾವುದೇ ಧ್ವನಿ ಪತ್ತೆಯಾಗಿಲ್ಲ. ದಯವಿಟ್ಟು ಮತ್ತೆ ಮಾತನಾಡಿ.",
        serverError: "ನಿಮ್ಮ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.",
        connectionError: "ಸರ್ವರ್ ಸಂಪರ್ಕ ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.",
        microphoneError: "ದಯವಿಟ್ಟು ಮೈಕ್ರೋಫೋನ್ ಅನುಮತಿಯನ್ನು ನೀಡಿ."
    }

};


// Speech Recognition API

const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

let recognition;

let isListening = false;
let isProcessing = false;
let isStarting = false;
let receivedResult = false;
let recognitionFailed = false;

let activeLanguage = languageSelect.value;


// Update microphone and language controls

function updateControls() {

    const busy = isStarting || isListening || isProcessing;

    micButton.disabled = !SpeechRecognition || busy;
    languageSelect.disabled = busy;
    speakResponse.disabled = busy;

    micButton.classList.toggle("listening", isListening);

    const selected = translations[languageSelect.value];

    if (isProcessing) {

        voiceStatus.textContent = selected.processing;

    } else if (isListening || isStarting) {

        voiceStatus.textContent = selected.listening;

    } else {

        voiceStatus.textContent = selected.tap;

    }

}


// Text-to-Speech Function

function speak(text, language = languageSelect.value) {

    if (!("speechSynthesis" in window)) {
        return;
    }

    if (typeof text !== "string" || !text.trim()) {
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
    responseText.textContent = selected.ready;

    userText.textContent = "";

    updateControls();

});


// Check Browser Support

if (SpeechRecognition) {

    recognition = new SpeechRecognition();

    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;


    // Start Listening

    recognition.onstart = function () {

        isStarting = false;
        isListening = true;

        updateControls();

    };


    // Receive Recognized Speech

    recognition.onresult = async function (event) {

        // Prevent duplicate or overlapping requests

        if (isProcessing || receivedResult) {
            return;
        }

        const requestLanguage = activeLanguage;
        const selected = translations[requestLanguage];

        // Safely collect and clean the recognized speech

        const transcript = (
            event.results[event.resultIndex]?.[0]?.transcript || ""
        ).trim();

        receivedResult = true;


        // Prevent empty questions from reaching Flask

        if (!transcript) {

            userText.textContent = "";

            responseText.textContent = selected.empty;

            return;

        }


        // Start processing

        isProcessing = true;

        userText.textContent = transcript;

        responseText.textContent = selected.processing;

        updateControls();


        // Set a request timeout

        const controller = new AbortController();

        const timeoutId = setTimeout(function () {

            controller.abort();

        }, 20000);


        try {

            const response = await fetch("/api/ask", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: transcript,
                    language: requestLanguage
                }),

                signal: controller.signal

            });


            // Safely read the backend response

            const data = await response.json().catch(function () {
                return null;
            });


            // Handle invalid requests

            if (response.status === 400) {

                console.error("Invalid request:", data);

                responseText.textContent = selected.error;

                return;

            }


            // Handle other backend errors

            if (!response.ok) {

                console.error(
                    "Backend error:",
                    response.status,
                    data
                );

                responseText.textContent = selected.serverError;

                return;

            }


            // Validate backend response

            if (
                !data ||
                typeof data.response !== "string" ||
                !data.response.trim()
            ) {

                responseText.textContent = selected.serverError;

                return;

            }


            // Ignore outdated responses

            if (languageSelect.value !== requestLanguage) {
                return;
            }


            // Display and speak the response

            console.log("Backend response:", data);

            responseText.textContent = data.response;

            speak(data.response, requestLanguage);


        } catch (error) {

            console.error("API error:", error);

            if (error.name === "AbortError") {

                responseText.textContent = selected.serverError;

            } else {

                responseText.textContent = selected.connectionError;

            }

        } finally {

            clearTimeout(timeoutId);

            isProcessing = false;

            updateControls();

        }

    };


    // Handle Speech Recognition Errors

    recognition.onerror = function (event) {

        console.error("Speech recognition error:", event.error);

        recognitionFailed = true;

        const selected = translations[activeLanguage];

        if (!isProcessing) {

            if (
                event.error === "not-allowed" ||
                event.error === "service-not-allowed"
            ) {

                responseText.textContent =
                    selected.microphoneError;

            } else if (event.error === "no-speech") {

                responseText.textContent =
                    selected.empty;

            } else {

                responseText.textContent =
                    selected.error;

            }

        }

    };


    // Stop Listening

    recognition.onend = function () {

        isStarting = false;
        isListening = false;

        // Handle recognition ending without any result

        if (
            !receivedResult &&
            !recognitionFailed &&
            !isProcessing
        ) {

            responseText.textContent =
                translations[activeLanguage].empty;

        }

        // Keep microphone disabled while API is processing

        updateControls();

    };


    // Microphone Button

    micButton.addEventListener("click", function () {

        if (isStarting || isListening || isProcessing) {
            return;
        }

        activeLanguage = languageSelect.value;

        recognition.lang = activeLanguage;

        receivedResult = false;
        recognitionFailed = false;

        window.speechSynthesis?.cancel();

        userText.textContent = "";

        isStarting = true;

        responseText.textContent =
            translations[activeLanguage].listening;

        updateControls();

        try {

            recognition.start();

        } catch (error) {

            console.error("Unable to start recognition:", error);

            isStarting = false;
            isListening = false;

            responseText.textContent =
                translations[activeLanguage].error;

            updateControls();

        }

    });

} else {

    micButton.disabled = true;

    voiceStatus.textContent =
        "Voice recognition is not supported. Try Google Chrome.";

}


// Listen to Response Button

speakResponse.addEventListener("click", function () {

    if (!isStarting && !isListening && !isProcessing) {

        speak(
            responseText.textContent,
            languageSelect.value
        );

    }

});
