
import nox


@nox.session(python="3.11")
def tests(session):
    session.install("pytest", "pytest-cov")
    session.env["PYTHONPATH"] = "."
    session.run(
        "pytest",
        "--cov=bibliotheque",
        "--cov-branch",
        "--cov-fail-under=80"
    )
