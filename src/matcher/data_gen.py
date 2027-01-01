import argparse
import json
import random
from datetime import datetime, timedelta
from pathlib import Path


CITIES = [
    "Lahore", "Karachi", "Islamabad", "Peshawar",
    "Faisalabad", "Multan", "Rawalpindi", "Quetta",
]

SKILLS = [
    "Python", "python ", "SQL", "Machine Learning",
    "machine learning", "Java", "JavaScript", "Node.js",
    "NodeJS", "React", "FastAPI", "Django", "Docker",
    "AWS", "Excel", "Pandas", "scikit-learn", "Git",
    "Communication", "Data Analysis", "PyTorch",
    "TensorFlow", "HTML", "CSS",
]

JOB_TITLES = [
    "Junior Python Developer",
    "Machine Learning Engineer",
    "Data Analyst",
    "Backend Developer",
    "Frontend Developer",
    "Full Stack Developer",
    "AI Engineer",
    "Data Scientist",
    "Software Engineer",
    "DevOps Engineer",
    "Business Intelligence Analyst",
    "NLP Engineer",
]

REFERENCE_DATE = datetime(2026, 12, 31, 12, 0, 0)


def generate_candidates(rng):
    candidates = []

    for number in range(1, 301):
        years_exp = rng.choices(
            population=list(range(0, 11)),
            weights=[25, 20, 16, 12, 9, 6, 4, 3, 2, 2, 1],
            k=1,
        )[0]

        skill_count = rng.randint(2, 10)
        raw_skills = rng.sample(SKILLS, k=skill_count)

        candidate = {
            "candidate_id": f"CAND-{number:03d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": (
                f"Candidate with {years_exp} years of experience. "
                f"Skills include {', '.join(raw_skills)}. "
                f"Interested in professional software and technology roles."
            ),
        }

        candidates.append(candidate)

    return candidates


def generate_jobs(rng):
    jobs = []

    for number in range(1, 61):
        required_count = rng.randint(2, 5)
        required_skills = rng.sample(SKILLS, k=required_count)

        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_count = rng.randint(1, 3)
        preferred_skills = rng.sample(
            remaining_skills, k=preferred_count
        )

        created_at = REFERENCE_DATE - timedelta(
            days=rng.randint(0, 183),
            hours=rng.randint(0, 23),
            minutes=rng.randint(0, 59),
        )

        jobs.append({
            "job_id": f"JOB-{number:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": created_at.isoformat(),
        })

    return jobs


def generate_applications(rng, candidates, jobs):
    applications = []

    candidate_ids = [candidate["candidate_id"] for candidate in candidates]
    job_ids = [job["job_id"] for job in jobs]

    # 1,200 unique candidate-job combinations.
    all_pairs = [
        (candidate_id, job_id)
        for candidate_id in candidate_ids
        for job_id in job_ids
    ]

    selected_pairs = rng.sample(all_pairs, k=1200)

    window_start = REFERENCE_DATE - timedelta(days=183)

    for candidate_id, job_id in selected_pairs:
        applied_at = window_start + timedelta(
            seconds=rng.randint(
                0, int((REFERENCE_DATE - window_start).total_seconds())
            )
        )

        applications.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": applied_at.isoformat(),
            "shortlisted": rng.choices([0, 1], weights=[75, 25], k=1)[0],
        })

    return applications


def write_jsonl(path, records):
    with path.open("w", encoding="utf-8", newline="\n") as file:
        for record in records:
            file.write(
                json.dumps(
                    record,
                    sort_keys=True,
                    ensure_ascii=False,
                    separators=(",", ":"),
                )
                + "\n"
            )


def generate_dataset(seed=42, output_dir=None):
    rng = random.Random(seed)

    if output_dir is None:
        output_dir = (
            Path(__file__).resolve().parents[2]
            / "data"
            / "synthetic"
        )
    else:
        output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)

    candidates = generate_candidates(rng)
    jobs = generate_jobs(rng)
    applications = generate_applications(rng, candidates, jobs)

    write_jsonl(output_dir / "candidates.jsonl", candidates)
    write_jsonl(output_dir / "jobs.jsonl", jobs)
    write_jsonl(output_dir / "applications.jsonl", applications)

    return {
        "candidates": candidates,
        "jobs": jobs,
        "applications": applications,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Generate deterministic synthetic recruitment datasets."
    )
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=Path, default=None)

    args = parser.parse_args()

    datasets = generate_dataset(
        seed=args.seed,
        output_dir=args.output_dir,
    )

    print("Synthetic datasets generated successfully.")
    for name, records in datasets.items():
        print(f"{name}: {len(records)} records")


if __name__ == "__main__":
    main()
