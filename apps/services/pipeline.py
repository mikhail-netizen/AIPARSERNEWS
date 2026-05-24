
from apps.services.ai import analyze_text
from apps.services.parser import fetch_news
from apps.services.scoring import calculate_risk, update_weights, weights
from apps.services.scraper import get_text
from ..models import Event, Mention


def run_pipeline():
    articles = fetch_news()

    created_events = []

    for article in articles:
        print("processing",article["title"])
        try:

            text = get_text(article["link"])
            if not text:
                continue

            ai_data = analyze_text(text)
            if not ai_data:
                print("AI failed")
                continue

            features = {
                "sentiment": ai_data["sentiment"],
                "emotion": ai_data["emotion"],
                "manipulation_score": ai_data["manipulation_score"]
            }

            risk = calculate_risk(features, weights)

            event = Event.objects.create(
                title = article["title"],
                summary = ai_data["summary"],
                risk_score = risk,
                is_attack = ai_data["is_attack"],
                features = features)

            Mention.objects.create(
                event = event,
                source = article["source"],
                url = article["link"],
                content = text,
                sentiment = ai_data["sentiment"],
                emotion = ai_data["emotion"],
                manipulation_score = ai_data["manipulation_score"]
            )

            created_events.append(event)
            print("Event created")

        except Exception as e:
            print(f"Error: {e}")
        continue

    training_events = Event.objects.exclude(
        real_outcome__isnull=True
    )

    new_weights = update_weights(
        training_events,
        weights
    )

    print(f"Updated weights: {new_weights}")

    return created_events

