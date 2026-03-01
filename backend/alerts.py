def check_alert(metric):

    alerts=[]

    if metric.cpu>90:
        alerts.append("HIGH CPU")

    if metric.memory>90:
        alerts.append("HIGH MEMORY")

    return alerts