## Perform NLP Operations using Python

import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient

load_dotenv()

client = TextAnalyticsClient(
    endpoint=os.environ["LANGUAGE_ENDPOINT"],
    credential=AzureKeyCredential(
        os.environ["LANGUAGE_KEY"]
    )
)

feedback = [
    "The support team was excellent, but "
    "the application performance was terrible.",

    "The application is working perfectly.",

    "The server has been unavailable for hours."
]

print("\n--- SENTIMENT ANALYSIS ---")

results = client.analyze_sentiment(
    documents=feedback,
    show_opinion_mining=True
)

for document in results:

    if document.is_error:
        print(document.error)
        continue

    print("\nSentiment:", document.sentiment)
    print("Scores:", document.confidence_scores)

    for sentence in document.sentences:

        for opinion in sentence.mined_opinions:

            print(
                "Target:", opinion.target.text,
                "| Sentiment:", opinion.target.sentiment
            )


print("\n--- ENTITY RECOGNITION ---")

text = (
    "Microsoft organized Azure training in "
    "Bengaluru on December 9, 2026. "
    "John attended the session."
)

result = client.recognize_entities([text])[0]

if not result.is_error:

    for entity in result.entities:

        print(
            entity.text,
            "| Category:", entity.category,
            "| Confidence:",
            round(entity.confidence_score, 2)
        )


print("\n--- KEY PHRASES ---")

result = client.extract_key_phrases(feedback)

for document in result:

    if not document.is_error:
        print(document.key_phrases)


print("\n--- LANGUAGE DETECTION ---")

documents = [
    "The application is unavailable.",
    "Bonjour, comment allez-vous?"
]

results = client.detect_language(documents)

for document in results:

    if not document.is_error:

        print(
            document.primary_language.name,
            document.primary_language.iso6391_name
        )

print("\n--- PII DETECTION ---")

text = (
    "Contact Alex at alex@example.com "
    "for technical assistance."
)

result = client.recognize_pii_entities(
    [text]
)[0]

if not result.is_error:

    print("Redacted:", result.redacted_text)

    for entity in result.entities:
        print(entity.category)