function scanWifi() {
    fetch('/scan')
    .then(response => response.json())
    .then(data => {
        let table = document.getElementById("wifiTable");

        // Clear previous rows and add header
        table.innerHTML = `
            <tr>
                <th>SSID</th>
                <th>Signal</th>
                <th>Encryption</th>
                <th>Risk</th>
            </tr>
        `;

        let labels = [];
        let signals = [];

        data.forEach(network => {
            table.innerHTML += `
                <tr>
                    <td>${network.ssid || "N/A"}</td>
                    <td>${network.signal || "N/A"}</td>
                    <td>${network.encryption || "Unknown"}</td>
                    <td style="color:${
                        network.risk === "Critical Risk" ? "red" :
                        network.risk === "Moderate Security" ? "orange" :
                        network.risk === "Secure" ? "green" : "black"
                    }">${network.risk || "Unknown"}</td>
                </tr>
            `;

            labels.push(network.ssid);
            signals.push(network.signal);
        });

        drawChart(labels, signals);
    })
    .catch(error => console.error("Error fetching networks:", error));
}

// Attach function to button
document.getElementById("scan-btn").addEventListener("click", scanWifi);

function drawChart(labels, signals) {
    let ctx = document.getElementById('signalChart').getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Signal Strength',
                data: signals,
                backgroundColor: 'rgba(54, 162, 235, 0.6)'
            }]
        },
        options: {
            scales: {
                y: { beginAtZero: true, max: 100 }
            }
        }
    });
}