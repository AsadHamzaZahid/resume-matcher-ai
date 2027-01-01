# Resume Matcher AI

An AI-powered resume matching system designed to help recruiters evaluate candidate profiles against job requirements through structured skill extraction, candidate ranking, and explainable matching.

## Current Development Status

**Week 1: Repository Bootstrap and Synthetic Data Generation**

This stage establishes the project structure and creates reproducible synthetic recruitment datasets. The matching engine, skill normalization, API, and fairness safeguards are planned for subsequent development stages.

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Synthetic Dataset

The generator creates three datasets:

| Dataset | Records | Description |
|---|---:|---|
| Candidates | 300 | Fictional candidate profiles |
| Jobs | 60 | Fictional job postings |
| Applications | 1,200 | Candidate-job application outcomes |

### Candidate Fields

- candidate_id
- city
- years_exp
- raw_skills
- resume_text

### Job Fields

- job_id
- title
- required_skills
- preferred_skills
- created_at

### Application Fields

- candidate_id
- job_id
- applied_at
- shortlisted

The data intentionally includes inconsistent skill casing, aliases, and varied experience levels to represent common data-cleaning challenges.

All records are synthetic and do not represent real candidates or employers.

## Requirements

- Python 3.10 or later
- pip

## Installation

Clone the repository:

```bash
git clone https://github.com/AsadHamzaZahid/resume-matcher-ai.git
cd resume-matcher-ai
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Generate Synthetic Data

Run from the repository root:

```bash
python -m src.matcher.data_gen
```

The generator uses seed `42` by default.

To use a different seed:

```bash
python -m src.matcher.data_gen --seed 123
```

To specify a different output directory:

```bash
python -m src.matcher.data_gen --output-dir data/custom
```

Generated files:

```text
data/synthetic/
├── candidates.jsonl
├── jobs.jsonl
└── applications.jsonl
```

## Run Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The tests verify:

- Expected dataset record counts.
- Dataset file creation.
- Deterministic output for identical seeds.
- Candidate and job schemas.
- Valid candidate-job references.
- Unique application combinations.
- Valid application outcomes and timestamps.

## Reproducibility

The generator uses a dedicated seeded random number generator and a fixed reference date.

The same seed and generator version produce byte-identical JSONL files.

This makes the datasets suitable for repeatable local development and automated testing.

## Security

- No paid API keys are required for Week 1.
- No real candidate personal information is used.
- Environment secrets must never be committed.
- `.env.example` contains configuration placeholders only.

## Roadmap

- Week 1: Repository setup and synthetic data generation.
- Week 2: Skill taxonomy and normalization.
- Week 3: Hybrid candidate matching and FastAPI routes.
- Week 4: Fairness checks and prompt guardrails.
- Weeks 5–6: Further internship deliverables.

## License

This project is currently maintained as an internship development project.
