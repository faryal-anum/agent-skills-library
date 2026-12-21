---
name: rag-evaluation
description: Measures retrieval and answer quality in a retrieval augmented generation system separately so failures are attributed to the right stage.
category: ai-engineering
version: 1.0.0
tags: [rag, retrieval, evaluation, embeddings]
triggers: [evaluate my rag system, retrieval quality, rag benchmark]
---

# RAG Evaluation

## When to use
Use when a retrieval augmented generation system gives wrong or incomplete answers and you need to know whether retrieval, chunking, or generation is at fault before changing anything.

## Inputs
- A question set with known correct answers and the source passages that support them
- Access to retrieved chunks per question, with scores and document identifiers
- Current chunking, embedding, and reranking configuration
- The generation prompt and model settings, held fixed during retrieval tests

## Workflow
1. Build the question set from real user queries plus deliberately hard cases: paraphrases, multi-hop questions, and questions with no answer in the corpus.
2. Score retrieval alone first: for each question, check whether a supporting passage appears in the top k results and at what rank.
3. Classify retrieval misses by cause: passage absent from corpus, chunk split the evidence, embedding mismatch, or reranker demotion.
4. Score generation separately by feeding gold passages directly; if answers are still wrong, the prompt or model is the problem, not retrieval.
5. Score end-to-end answers for correctness and faithfulness to retrieved context, flagging claims with no supporting chunk.
6. Change one variable at a time (chunk size, overlap, embedding model, k, reranker) and rerun the full set after each change.
7. Track latency and cost alongside quality; a small gain that doubles response time may not be worth shipping.

## Output format
A report with retrieval metrics (hit rate at k, mean rank of first supporting passage), generation metrics on gold context, end-to-end correctness and faithfulness rates, a failure breakdown by cause with example questions, and the single next change recommended with its expected effect.

## Quality checks
- Question set includes unanswerable questions and the system is rewarded for declining them
- Retrieval and generation are scored independently before end-to-end scoring
- Every configuration change is evaluated on the identical frozen question set
- Faithfulness checks cite the chunk supporting each claim, or mark it unsupported

## Pitfalls
- Tuning chunk size by intuition while retrieval misses are actually corpus gaps
- Evaluating only on questions written from the documents, which overstates real performance
- Increasing k to hide ranking problems and overwhelming the generator with noise
- Reporting answer quality without checking whether answers are grounded in retrieved text
- Crediting the generator for answers it produced from memory, not retrieved evidence
- Optimising for benchmark questions that real users never ask
