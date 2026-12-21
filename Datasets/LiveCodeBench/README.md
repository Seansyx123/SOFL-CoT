# LiveCodeBench • code_generation_lite • release_v6
Source: https://huggingface.co/datasets/livecodebench/code_generation_lite/tree/0fe84c3912ea0c4d4a78037083943e8f0c4dd505
Dataset authors: Jain et al., LiveCodeBench, https://arxiv.org/abs/2403.07974

Filter: contest_date >= 2024-01-01. All matching records are retained in source order within each year. Competition dates do not establish first publication dates. This is a new date filter, not a reconstruction of the 100 problems in Table IV.

2024: 547 questions, {'medium': 192, 'hard': 192, 'easy': 163}
2025: 182 questions, {'easy': 45, 'medium': 55, 'hard': 82}

- index.csv includes the source JSONL filename and 1-based line number. Match by platform and question_id.
- 2024.jsonl and 2025.jsonl retain the source fields including public tests, except private_test_cases. Do not use this compact export alone to calculate benchmark scores.
- To reconstruct the full version including private tests, run `python3 extract.py` here with Python 3.9+ and internet access. It downloads all six pinned source files (~4.49 GB), checks SHA-256 and writes filtered files to LiveCodeBench_full/. Allow at least 10 GB free. No test code is executed.
