# Lab 11 — CI/CD Pipeline & Security Scan

## Goal

Add a GitHub Actions workflow to your team's project repository that runs the
test suite on every push and pull request, and scan the code for common
security issues.

## Tasks

1. Create `.github/workflows/ci.yml` in your project repository.
2. Trigger on `push` and `pull_request` to `main`.
3. Set up Python 3.11, install `requirements.txt`, and run `pytest`.
   - Tests must mock Firebase/Firestore. CI must not call a real database.
4. Add a `bandit` scan step and keep the report as a workflow artifact.
5. Prove the pipeline can fail:
   - On a branch, add a deliberately failing test, push, and open a PR.
   - Confirm the pipeline rejects the change.
   - Fix the test and confirm the pipeline turns green.
6. Merge the working pipeline to `main`.

## Definition of Done

- [ ] `.github/workflows/ci.yml` exists on `main`
- [ ] A push or PR triggers the workflow
- [ ] `pytest` runs and passes with mocked Firebase/Firestore
- [ ] `bandit` runs and its report is uploaded as an artifact
- [ ] A failing PR was rejected and documented with a screenshot
- [ ] `main` is green before the final demo

## Files in this starter repo

- `example-ci.yml` — starting workflow; copy it to
  `.github/workflows/ci.yml` in your project repo and adapt it as needed.
- `demo_project/` — optional tiny sandbox (`calculator.py` + passing pytest
  tests) if you want to try the workflow before touching your project repo.
  Run `pytest tests -q` from inside `demo_project/` to verify it locally.
