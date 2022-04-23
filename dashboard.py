def get_dashboard_summary(user_id, year, month):
    return {
        'total_spent': get_monthly_summary(user_id, year, month),
        'by_category': get_spending_by_category(user_id, year, month),
        'alerts': check_budget_alerts(user_id, year, month)
    }
