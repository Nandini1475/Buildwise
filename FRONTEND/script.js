let chart;
async function generate() {
    const res = await fetch('http://127.0.0.1:8000/generate-plan', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            city: document.getElementById('city').value,
            area: parseFloat(document.getElementById('area').value),
            floors: parseInt(document.getElementById('floors').value),
            project_type: document.getElementById('type').value
        })
    });

    if(res.ok) {
        const data = await res.json();
        document.getElementById('res-box').style.display = 'block';
        document.getElementById('cost-val').innerText = data.total_cost;
        document.getElementById('m-c').innerText = `₹${data.materials.cement}`;
        document.getElementById('m-s').innerText = `₹${data.materials.steel}`;
        document.getElementById('m-sa').innerText = `₹${data.materials.sand}`;
        document.getElementById('m-b').innerText = `₹${data.materials.bricks}`;
        
        const ctx = document.getElementById('chart').getContext('2d');
        if(chart) chart.destroy();
        chart = new Chart(ctx, {
            type: 'line', data: {
                labels: ['Start', 'Structure', 'Finishing'],
                datasets: [{ label: 'Budget Flow', data: [10, 60, 100], borderColor: '#10b981', tension: 0.4 }]
            }
        });
    } else { alert("Check your inputs!"); }
}