const map = L.map('map').setView([19.0760, 72.8777], 12);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);

fetch('/api/map-data').then(r => r.json()).then(data => {
  data.reports.forEach(r => {
    if(r.lat && r.lng){
      L.marker([r.lat, r.lng]).addTo(map)
        .bindPopup(`<b>${r.disaster_type}</b><br>${r.description}<br>Severity: <b>${r.severity}</b><br>Status: ${r.status}`);
    }
  });
  data.shelters.forEach(s => {
    L.marker([s.lat, s.lng]).addTo(map).bindPopup(`<b>${s.name}</b><br>${s.address}<br>Contact: ${s.contact}`);
  });
  data.hospitals.forEach(h => {
    L.marker([h.lat, h.lng]).addTo(map).bindPopup(`<b>${h.name}</b><br>${h.address}<br>Contact: ${h.contact}`);
  });
});