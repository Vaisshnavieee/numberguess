const apiKey = "YOUR_API_KEY";

function getWeather() {
    const city = document.getElementById("city").value;

    if (city === "") {
        alert("Please enter a city name");
        return;
    }

    fetch(`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}&units=metric`)
        .then(response => response.json())
        .then(data => {
            document.getElementById("cityName").innerText = data.name;
            document.getElementById("temp").innerText = `🌡️ Temperature: ${data.main.temp} °C`;
            document.getElementById("desc").innerText = `☁️ Weather: ${data.weather[0].description}`;
            document.getElementById("humidity").innerText = `💧 Humidity: ${data.main.humidity}%`;
        })
        .catch(() => {
            alert("City not found!");
        });
}
