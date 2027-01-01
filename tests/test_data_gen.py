import json
from datetime import datetime
from pathlib import Path

from src.matcher.data_gen import generate_dataset


def read_jsonl(path):
    with path.open("r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def test_dataset_record_counts(tmp_path):
    datasets = generate_dataset(42, tmp_path)

    assert len(datasets["candidates"]) == 300
    assert len(datasets["jobs"]) == 60
    assert len(datasets["applications"]) == 1200


def test_dataset_files_are_created(tmp_path):
    generate_dataset(42, tmp_path)

    assert (tmp_path / "candidates.jsonl").exists()
    assert (tmp_path / "jobs.jsonl").exists()
    assert (tmp_path / "applications.jsonl").exists()


def test_same_seed_produces_identical_files(tmp_path):
    first = tmp_path / "first"
    second = tmp_path / "second"

    generate_dataset(42, first)
    generate_dataset(42, second)

    for filename in (
        "candidates.jsonl",
        "jobs.jsonl",
        "applications.jsonl",
    ):
        assert (first / filename).read_bytes() == (
            second / filename
        ).read_bytes()


def test_candidate_schema_and_ids(tmp_path):
    generate_dataset(42, tmp_path)
    candidates = read_jsonl(tmp_path / "candidates.jsonl")

    assert len({item["candidate_id"] for item in candidates}) == 300

    for candidate in candidates:
        assert set(candidate) == {
            "candidate_id",
            "city",
            "years_exp",
            "raw_skills",
            "resume_text",
        }
        assert isinstance(candidate["years_exp"], int)
        assert 0 <= candidate["years_exp"] <= 10
        assert isinstance(candidate["raw_skills"], list)
        assert isinstance(candidate["resume_text"], str)


def test_job_schema_and_ids(tmp_path):
    generate_dataset(42, tmp_path)
    jobs = read_jsonl(tmp_path / "jobs.jsonl")

    assert len({item["job_id"] for item in jobs}) == 60

    for job in jobs:
        assert set(job) == {
            "job_id",
            "title",
            "required_skills",
            "preferred_skills",
            "created_at",
        }
        assert len(job["required_skills"]) >= 2
        assert len(job["preferred_skills"]) >= 1
        datetime.fromisoformat(job["created_at"])


def test_application_references_and_outcomes(tmp_path):
    generate_dataset(42, tmp_path)

    candidates = read_jsonl(tmp_path / "candidates.jsonl")
    jobs = read_jsonl(tmp_path / "jobs.jsonl")
    applications = read_jsonl(tmp_path / "applications.jsonl")

    candidate_ids = {item["candidate_id"] for item in candidates}
    job_ids = {item["job_id"] for item in jobs}

    pairs = set()

    for application in applications:
        assert application["candidate_id"] in candidate_ids
        assert application["job_id"] in job_ids
        assert application["shortlisted"] in (0, 1)

        pair = (
            application["candidate_id"],
            application["job_id"],
        )
        assert pair not in pairs
        pairs.add(pair)

        applied_at = datetime.fromisoformat(application["applied_at"])
        assert (
            datetime(2026, 6, 30, 12, 0, 0)
            <= applied_at
            <= datetime(2026, 12, 31, 12, 0, 0)
        )


def test_application_schema(tmp_path):
    generate_dataset(42, tmp_path)
    applications = read_jsonl(tmp_path / "applications.jsonl")

    for application in applications:
        assert set(application) == {
            "candidate_id",
            "job_id",
            "applied_at",
            "shortlisted",
        }
