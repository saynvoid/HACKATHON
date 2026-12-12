
const form = document.getElementById("riskForm");
const result = document.getElementById("result");

form.addEventListener("submit", function(event) {
    event.preventDefault();

    const location = document.getElementById("location").value;
    const rainfall = Number(document.getElementById("rainfall").value);
    const slope = Number(document.getElementById("slope").value);
    const change = document.getElementById("change").value === "true";

    result.textContent =
        `Analyzing ${location}... Rainfall: ${rainfall} mm, ` +
        `Slope: ${slope}°, Surface change: ${change}`;
});
