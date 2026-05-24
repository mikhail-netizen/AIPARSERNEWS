
weights = {
    "sentiment": 0.5,
    "manipulation": 0.4,
    "anger": 0.3,
    "fear": 0.2
}


def calculate_risk(data, weights):
    sentiment = abs(min(data["sentiment"], 0))
    manipulation = data["manipulation_score"]
    emotion = data["emotion"]

    risk = (
        sentiment * weights["sentiment"] +
        manipulation * weights["manipulation"]
    )

    if emotion in weights:
        risk += weights[emotion]

    return round(min(risk, 1), 2)


def update_weights(events, weights):
    for e in events:
        if not e.real_outcome:
            continue

        if e.real_outcome == "noise" and e.risk_score > 0.7:
            weights["sentiment"] -= 0.01
            weights["manipulation"] -= 0.01

        if e.real_outcome == "crisis" and e.risk_score < 0.5:
            weights["sentiment"] += 0.02
            weights["manipulation"] += 0.02

    return weights

