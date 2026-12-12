const chartData = document.getElementById("chart-weeks");

function formatPace(secondsPerMile) {
    const totalSeconds = Math.round(secondsPerMile);
    const minutes = Math.floor(totalSeconds / 60);
    const seconds = String(totalSeconds % 60).padStart(2, "0");
    return `${minutes}:${seconds}`;
}

if (chartData) {
    const weeks = JSON.parse(chartData.textContent);
    const labels = weeks.map(week => week.week);

    new Chart(document.getElementById("weekly-distance"), {
        type: "bar",
        data: {
            labels,
            datasets: [{
                label: "Distance (mi)",
                data: weeks.map(week => week.distance_miles)
            }]
        }
    });

    new Chart(document.getElementById("weekly-heart-rate"), {
        type: "line",
        data: {
            labels,
            datasets: [{
                label: "Average running heart rate (bpm)",
                data: weeks.map(week => week.avg_hr),
                spanGaps: false
            }]
        }
    });

    new Chart(document.getElementById("weekly-pace"), {
        type: "line",
        data: {
            labels,
            datasets: [{
                label: "Average moving pace (min/mi)",
                data: weeks.map(week => week.pace_seconds_per_mile),
                spanGaps: false
            }]
        },
        options: {
            scales: {
                y: {
                    ticks: { callback: formatPace }
                }
            },
            plugins: {
                tooltip: {
                    callbacks: {
                        label: context => `${formatPace(context.parsed.y)} min/mi`
                    }
                }
            }
        }
    });
}
