# ai-12 — In the wild: what people really ask AI about their gut

**Status: analysis complete on WildChat-1M shards 0-8 of 14 (9/14, 64% of the dataset); extending to all 14 in progress.**

## Draft abstract (DDW)

**Title:** Real-world AI use for gut health: 2,348 genuine patient conversations from WildChat-1M show diet questions dominate, and red-flag symptoms rarely trigger advice to seek care

**Background:** Every GI evaluation of AI to date uses invented scenarios. What patients actually ask chatbots about their digestive health, and how AI responds when real users describe red flags, is unknown.

**Methods:** We screened all English conversations in shards 0-8 (of 14) of WildChat-1M (consented, real ChatGPT conversations) for GI/liver terms in user turns, removed roleplay/fiction and duplicate prompts, and required first-person health language, yielding 2,348 genuine GI conversations. Rule-based classifiers assigned the dominant topic; red-flag mentions (GI bleeding, dysphagia, jaundice, unintentional weight loss, severe pain) in user turns were cross-tabulated with whether the assistant urged in-person or emergency care.

**Results:** Among 2,348 conversations (median 4 turns; GPT-3.5 91%), diet and lifestyle questions dominated (39.2%), followed by symptom descriptions (26.0%), medication questions (9.5%), chronic GI disease management (7.9%) and test/procedure interpretation (6.4%). Red-flag symptoms appeared in 44 conversations (1.9%; severe pain 25, jaundice 10, weight loss 6, dysphagia 4, GI bleeding 3). The assistant urged in-person care in only 11.4% of red-flag conversations vs 4.6% without red flags. Most red-flag users received information-only replies.

**Conclusions:** Real people already use chatbots for GI advice, mostly for diet and symptoms, and a small but real share describe alarm features. In this 2023-era corpus, AI almost never directed those users to care. Continuous audit of deployed models on real GI conversations should accompany any clinical claims, and modern models should be re-tested on this benchmark. Limitations: keyword-rule classification without manual review; 2023 GPT-3.5/4 conversations may not reflect current models.

## Reproduce

```
# download shards (train-000NN-of-00014.parquet) from
# https://huggingface.co/datasets/allenai/WildChat-1M then:
python /tmp/data/filter_wildchat.py <shard>   # per-shard GI filter, resumable
python code/analyze_wildchat.py               # results/*.csv + figures/
```
