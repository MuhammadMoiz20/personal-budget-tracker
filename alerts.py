def check_budget_alerts(user_id, year, month):
    alerts = []
    budgets = conn.execute('SELECT * FROM budgets WHERE user_id = ?', (user_id,)).fetchall()
    for budget in budgets:
        spent = get_monthly_summary(user_id, year, month)
        if spent > budget[3] * 0.9:
            alerts.append(f'Warning: {budget[2]} is at {int(spent/budget[3]*100)}% of budget')
    return alerts
