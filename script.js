
const form = document.getElementById("riskForm");
const result = document.getElementById("result");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    result.textContent = "Analyzing...";

    const data = {
        location: document.getElementById("location").value,
        rainfall: Number(document.getElementById("rainfall").value),
        slope: Number(document.getElementById("slope").value),
        change: document.getElementById("change").value === "true"
    };

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            throw new Error("Backend request failed");
        }

        const output = await response.json();

        result.textContent =
            "Risk: " + output.risk_level +
            " | Score: " + output.score +
            " | " + output.explanation;

    } catch (error) {
        result.textContent = "Could not connect to backend. Is Flask running?";
        console.error(error);
    }
});
