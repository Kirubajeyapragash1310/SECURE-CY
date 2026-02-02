fetch("/dashboard_data")
.then(res => res.json())
.then(data => {
  users.textContent = data.total_users;
  sessions.textContent = data.active_sessions;
  status.textContent = data.security_status;
  alertCount.textContent = data.alerts_count;
  notify.textContent = data.notifications;

  data.alerts.forEach(a => {
    alerts.innerHTML += `<div class="alert">❗ ${a.message}</div>`;
  });

  data.activity.forEach(a => {
    activity.innerHTML += `<li>${a.user} logged in at ${a.time}</li>`;
  });
});
