# Retrieval baseline — LGIR-S-Agentic-Experience-Principles

Source pin: `c0e10ff7bc007a31311dbde7593ad123b4a42cbf`. 27 selected sources, 185 chunks in 1 compressed JSONL shards; 8 soft target oversize chunks retained intact, 27 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five hit floor: 25/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 89.3% | 89.3% | 89.3% | 0.848 | 78.6% |
| fielded_lexical | 71.4% | 71.4% | 71.4% | 0.547 | 50.0% |
| lexical_fusion | 92.9% | 92.9% | 92.9% | 0.794 | 85.7% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 87.5% | 50.0% | 12.5% | 0.781 | 0.0% |
| fielded_lexical | 87.5% | 56.2% | 25.0% | 0.781 | 0.0% |
| lexical_fusion | 87.5% | 62.5% | 37.5% | 0.750 | 25.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

These observed floors are regression diagnostics, not targets or release criteria. The published challenge set is small and public. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.
