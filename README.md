# News Briefing Agent

Deduplicates mock headlines by title similarity, ranks by relevance and recency decay, approval-gates publishing.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "items": [
    {
      "title": "ESP32 prices fall as supply improves",
      "source": "MockWire",
      "age_h": 2,
      "tags": [
        "esp32",
        "price"
      ],
      "score": 1.918
    },
    {
      "title": "New LoRa module launches in India",
      "source": "MockWire",
      "age_h": 10,
      "tags": [
        "lora",
        "india"
      ],
      "score": 1.624
    },
    {
      "title": "Campus hackathon registrations open",
      "source": "MockCampus",
      "age_h": 30,
      "tags": [
        "hackathon"
      ],
      "score": 1.071
    },
    {
      "title": "Battery recycling rules updated",
      "source": "MockGov",
      "age_h": 50,
      "tags": [
        "battery",
        "policy"
      ],
      "score": 0.353
    }
  ],
  "status": "pending_approval",
  "audit": [
    "1 duplicates/old dropped by dedup+rank",
    "publish requires approval"
  ]
}
```

## Files

- `news_briefing_agent.py` — core logic
- `main.py` — CLI
- `sample_articles.json` — sample input
- `tests/test_news_briefing_agent.py` — unit tests (7 passing)
- `REPORT.md` — build report
