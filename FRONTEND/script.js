let chart;

async function generate() {
    const city = document.getElementById('city').value;
    const area = document.getElementById('area').value;
    const floors = document.getElementById('floors').value;
    const type = document.getElementById('type').value;

    const res = await fetch('http://127.0.0.1:8000/generate-plan', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ city, area: parseFloat(area), floors: parseInt(floors), project_type: type })
    });

    if(res.ok) {
        const data = await res.json();
        document.getElementById('res-box').style.display = 'block';
        document.getElementById('cost-val').innerText = data.cost;
        document.getElementById('time-val').innerText = `⏱ ${data.time} Months`;

        // Update Material Quantities and their specific sub-costs
        const m = data.materials;
        document.getElementById('m-c-qty').innerText = `${m.cement.qty} Bags`;
        document.getElementById('m-c-cost').innerText = `Total: ₹${m.cement.total.toLocaleString()}`;

        document.getElementById('m-s-qty').innerText = `${m.steel.qty} Kg`;
        document.getElementById('m-s-cost').innerText = `Total: ₹${m.steel.total.toLocaleString()}`;

        document.getElementById('m-sa-qty').innerText = `${m.sand.qty} Tons`;
        document.getElementById('m-sa-cost').innerText = `Total: ₹${m.sand.total.toLocaleString()}`;

        document.getElementById('m-b-qty').innerText = `${m.bricks.qty} Pcs`;
        document.getElementById('m-b-cost').innerText = `Total: ₹${m.bricks.total.toLocaleString()}`;

        updateChart(m);
    } else { alert("Error: Please check if city exists and inputs are valid."); }
}

function updateChart(m) {
    const ctx = document.getElementById('chart').getContext('2d');
    if(chart) chart.destroy();
    chart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Cement', 'Steel', 'Sand', 'Bricks'],
            datasets: [{
                label: 'Material Expenses (2026)',
                data: [m.cement.total, m.steel.total, m.sand.total, m.bricks.total],
                backgroundColor: '#10b981', borderRadius: 8
            }]
        },
        options: {
            scales: { y: { beginAtZero: true, grid: { color: 'rgba(255,255,255,0.05)' } } }
        }
    });
}