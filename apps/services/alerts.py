def check_events(event):
    if event.risk_score > 0.7:
        print(f"HIGH RISK {event.title}")



"""буду переделывать"""