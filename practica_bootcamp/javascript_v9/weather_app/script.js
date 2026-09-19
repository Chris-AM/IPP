const API_URL = "https://weather-proxy.freecodecamp.rocks/api/city/";

async function getWeather(city) {
  try {
    const response = await fetch(`${API_URL}${city}`);
    if (!response.ok) {
      throw new Error(`Weather information for city '${city}' not found.`);
    }
    return await response.json();
  } catch (error) {
    console.error(error);
  }
}

async function showWeather(city) {
  const data = await getWeather(city);

  if (!data) {
    alert("Something went wrong, please try again later");
    return;
  }

  const weather = (data.weather && data.weather[0]) || {};
  const main = data.main || {};
  const wind = data.wind || {};

  const setText = (id, value) => {
    document.getElementById(id).textContent =
      value === undefined || value === null ? "N/A" : value;
  };

  const icon = document.getElementById("weather-icon");
  if (weather.icon) {
    icon.src = weather.icon;
    icon.alt = weather.description || "Weather icon";
  }

  setText("location", data.name);
  setText("weather-main", weather.main);
  setText("main-temperature", main.temp);
  setText("feels-like", main.feels_like);
  setText("humidity", main.humidity);
  setText("wind", wind.speed);
  setText("wind-gust", wind.gust);

  document.getElementById("weather-info").classList.remove("hidden");
}

document.getElementById("get-weather-btn").addEventListener("click", () => {
  const city = document.getElementById("city-select").value;
  if (!city) {
    return;
  }
  showWeather(city);
});
