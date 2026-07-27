fetch('/api/analytics-data').then(r => r.json()).then(data => {
  const palette = ['#ff3b3b','#ffb020','#20c997','#4dabf7','#845ef7','#f06595'];

  new Chart(document.getElementById('typeChart'), {
    type: 'doughnut',
    data: { labels: Object.keys(data.by_type), datasets: [{ data: Object.values(data.by_type), backgroundColor: palette }] },
    options: { plugins: { legend: { labels: { color: '#eef0f6' } } } }
  });

  new Chart(document.getElementById('severityChart'), {
    type: 'bar',
    data: { labels: Object.keys(data.by_severity), datasets: [{ label: 'Reports', data: Object.values(data.by_severity), backgroundColor: '#ff3b3b' }] },
    options: { scales: { x: { ticks: { color: '#eef0f6' } }, y: { ticks: { color: '#eef0f6' } } }, plugins: { legend: { labels: { color: '#eef0f6' } } } }
  });

  new Chart(document.getElementById('statusChart'), {
    type: 'pie',
    data: { labels: Object.keys(data.by_status), datasets: [{ data: Object.values(data.by_status), backgroundColor: palette }] },
    options: { plugins: { legend: { labels: { color: '#eef0f6' } } } }
  });

  new Chart(document.getElementById('monthChart'), {
    type: 'line',
    data: { labels: Object.keys(data.by_month), datasets: [{ label: 'Reports per Month', data: Object.values(data.by_month), borderColor: '#4dabf7', tension: 0.3, fill: true, backgroundColor: 'rgba(77,171,247,0.2)' }] },
    options: { scales: { x: { ticks: { color: '#eef0f6' } }, y: { ticks: { color: '#eef0f6' } } }, plugins: { legend: { labels: { color: '#eef0f6' } } } }
  });
});