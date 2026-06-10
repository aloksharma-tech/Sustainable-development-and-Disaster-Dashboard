function fetchPopulation() {
    fetch('/api/population')
        .then(response => response.json())
        .then(data => {
            document.getElementById('population').innerText = `Current Population: ${data.population.toLocaleString()}`;
        });
}

function predictPopulation() {
    const year = prompt('Enter a year (e.g. 2030):', 2030);
    if (year) {
        fetch(`/api/predict_population?year=${year}`)
            .then(response => response.json())
            .then(data => {
                document.getElementById('population-predict').innerText =
                    `Predicted population for ${year}: ${data.predicted_population.toLocaleString()}`;
            });
    }
}

function fetchAQI() {
    const city = document.getElementById('city-input').value;
    document.getElementById('aqi-result').innerText = 'Loading...';
    fetch(`/api/aqi?city=${encodeURIComponent(city)}`)
        .then(response => response.json())
        .then(data => {
            if (data.status === "success") {
                document.getElementById('aqi-result').innerText = `AQI in ${city}: ${data.aqi}`;
            } else {
                document.getElementById('aqi-result').innerText = `No data available for ${city}.`;
            }
        });
}

// SDG Progress Quiz (simple)
function showSDGQuiz() {
    const quizQ = "Which SDG is most important to you? (1-Poverty, 3-Health, 4-Education, 13-Climate Action, 17-Partnerships)";
    const userChoice = prompt(quizQ, "4");
    let result = "";
    switch (userChoice) {
        case "1": result = "You care about ending poverty! 💪"; break;
        case "3": result = "You support better health for all! 🏥"; break;
        case "4": result = "Education is empowerment! 📚"; break;
        case "13": result = "Climate action champions change! 🌱"; break;
        case "17": result = "Global partnerships make big impact! 🌍"; break;
        default: result = "Thanks for participating!";
    }
    document.getElementById('quiz-area').innerText = result;
}

// Eco Action Suggestion Box
const ecoTips = [
    "Carry your own water bottle and avoid single-use plastics.",
    "Switch to energy-saving LED bulbs at home.",
    "Plant a tree or support tree plantation drives.",
    "Cut down on food waste—plan your meals.",
    "Try public transport or cycling for short distances.",
    "Share unused clothes/toys with those in need.",
    "Use cloth bags for shopping."
];

function suggestEcoAction() {
    const tip = ecoTips[Math.floor(Math.random() * ecoTips.length)];
    document.getElementById('eco-tip').innerText = tip;
}

window.onload = fetchPopulation;
