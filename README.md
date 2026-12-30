# ci-github-actions-dem

CI with GitHub Actions

A simple Continuous Integration (CI) project demonstrating automated workflows using GitHub Actions.

Workflows

1. Basic CI & Unit Tests

Automatically triggered on every push to main.

Checks out the repository and sets up Python.

Runs three unit tests using Python's built-in unittest framework.

Uses a matrix to test compatibility with Python 3.7, 3.8, 3.9, and 3.10.

2. Scheduled CI

Runs daily at 00:00 UTC using cron (0 0 * * *).

Supports manual execution via workflow_dispatch.

Prints Scheduled build completed successfully! to the workflow logs.

Run Tests Locally

python3 -m unittest discover -v

Technologies

Git, GitHub Actions, Python, unittest, YAML, Linux, and Cron.

Results

CI workflow: Successful

Python matrix: 4/4 jobs passed

Scheduled workflow: Manual execution verified successfullyo
