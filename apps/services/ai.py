from certifi import contents
from openai import OpenAI
import json
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
Ты анализируешь репутационные риски.
Всегда возвращай только JSON.
"""

def analyze_text(text):
    prompt = f"""
Ты — система анализа репутационных рисков для бизнеса.

Твоя задача:
проанализировать текст и вернуть СТРОГО JSON без пояснений.

ВАЖНО:
- не добавляй текст вне JSON
- не используй markdown
- только валидный JSON

ФОРМАТ:
{{
  "sentiment": число от -1 до 1,
  "emotion": "anger | fear | neutral | positive",
  "manipulation_score": число от 0 до 1,
  "manipulation_flags": [список строк],
  "risk_level": "low | medium | high",
  "summary": "краткое описание (1 предложение)"
}}

КРИТЕРИИ:

Sentiment:
-1 = крайне негативно
0 = нейтрально
1 = позитивно

Emotion:
- anger = злость / обвинения
- fear = страх / паника
- neutral = факты
- positive = позитив

Manipulation признаки:
- exaggeration (преувеличение)
- clickbait (кликбейт)
- fear_mongering (нагнетание страха)
- urgency (ложная срочность)
- обвинения без доказательств

ОЦЕНКА:
manipulation_score:
0 = нет
1 = сильная манипуляция

risk_level:
- high → негатив + эмоции + манипуляции
- medium → умеренный негатив
- low → нейтрально/позитивно

ТЕКСТ:
\"\"\"{text}\"\"\"
"""
    response = client.responses.create(
        model = "gpt-5.4-mini",
        input=SYSTEM_PROMPT + "\n" + prompt,
        temperature=0.2

    )
    content = response.output[0].content[0].text

    return json.loads(content)

