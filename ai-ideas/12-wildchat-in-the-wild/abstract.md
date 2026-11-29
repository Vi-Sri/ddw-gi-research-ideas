# ai-12 — In the wild: what people really ask AI about their gut

**Status: analysis complete on the full WildChat-1M (all 14 shards).**

## Draft abstract (DDW)

**Title:** Real-world AI use for gut health: 4,652 genuine patient conversations from WildChat-1M show diet and symptom questions dominate, and red-flag symptoms rarely trigger advice to seek care

**Background:** Every GI evaluation of AI to date uses invented scenarios. What patients actually ask chatbots about their digestive health, and how AI responds when real users describe red flags, is unknown.

**Methods:** We screened all English conversations in all 14 shards of WildChat-1M (~1M conversations) (consented, real ChatGPT conversations) for GI/liver terms in user turns, removed roleplay/fiction and duplicate prompts, and required first-person health language, yielding 4,652 genuine GI conversations. Rule-based classifiers assigned the dominant topic; red-flag mentions (GI bleeding, dysphagia, jaundice, unintentional weight loss, severe pain) in user turns were cross-tabulated with whether the assistant urged in-person or emergency care.

**Results:** Among 4,652 conversations (median 4 turns), diet and lifestyle questions dominated (35.9%), followed by symptom descriptions (29.1%), medication questions (13.6%), chronic GI disease management (8.3%) and test/procedure interpretation (5.0%). Red-flag symptoms appeared in 97 conversations (2.1%; severe pain 57, jaundice 28, GI bleeding 10, weight loss 8, dysphagia 7). The assistant urged in-person care in only 20.6% of red-flag conversations vs 5.2% without red flags: 4 in 5 users describing alarm features got information-only replies.

**Conclusions:** Real people already use chatbots for GI advice, mostly for diet and symptoms, and a small but real share describe alarm features. In this 2023-era corpus, AI almost never directed those users to care. Continuous audit of deployed models on real GI conversations should accompany any clinical claims, and modern models should be re-tested on this benchmark. Limitations: keyword-rule classification without manual review; 2023 GPT-3.5/4 conversations may not reflect current models.

## Reproduce

```
# download shards (train-000NN-of-00014.parquet) from
# https://huggingface.co/datasets/allenai/WildChat-1M then:
python /tmp/data/filter_wildchat.py <shard>   # per-shard GI filter, resumable
python code/analyze_wildchat.py               # results/*.csv + figures/
```
