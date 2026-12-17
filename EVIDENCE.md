---
editor_options: 
  markdown: 
    wrap: 72
---

# Coursework evidence

Use these headings to organise your own results and explanations.
Replace bracketed prompts and remove unused prompts. Supplied headings
are permitted reuse; the evidence and explanation must be your own.
Refer to short saved logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the
final release checks. Record the final release hash, CI run and
fresh-checkout outcome in the separately submitted `SUBMISSION.txt`,
outside the repository, and submit the final CI run as a separate PDF or
screenshot.

## 1. Starting point and Git review

-   Starting commit: e5a3cc808176a7f60da1334ab43bb004a701179d
-   Reused lab files, tests and examples: imported batch_calculator,
    /data, EVIDENCE.md, used previous lab work up to week 5 and
    batch_runner from student pack
-   Feature branch and PR: My feature branch was called coursework,
    <https://github.com/charlottelang123/calculatorCW/pull/3> The image
    named PR_coursework.png within evidence shows that I have used this
    branch, example_PR_changes.png shows the changes done within that PR
    and files_changed.png shows the files added to and changed within
    this PR. In my PR I explain some of the more vital changes but
    leaves out the adding of /data, as well as other student pack
    imports and /evidence from the PR explanation.
-   Self-review: I reviewed any changes in my feature branch before
    merging a pull request.I checked the status and added any extra
    functionality needed from the student pack. I used git to manage my
    branch, coursework, and started with up week 5 worth of calculator
    related lab work.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An
initially missing feature is acceptable; retain the test in the final
suite.

-   Requirement and retained test: R7, test_batch_calculator
-   Expected result and actual failure: My expected result was for it to
    fail with an NotImplementedError before I completed batch_calculator
    and that was what I received
-   Before/fix commits: before: b8e8f350a4e98f35eaaee4303bd469c14729e96a
    fix: 9e6db8082bae5c35bf52f2b2842d6e0aca47a804
-   Failing/passing local runs: I ran python3 -m pytest -v, before
    fixing it returned my normal calculator test as a pass but all of my
    batch calculator tests as a fail and after implementing code, that
    flagged all of the errors required and if none were found then
    called the original calculator code, it passed the tests.
-   Failing/passing CI runs: Failing:
    <https://github.com/charlottelang123/calculatorCW/actions/runs/49381151051/job/151979856618>
    b8e8f350a4e98f35eaaee4303bd469c14729e96a Passing:
    <https://github.com/charlottelang123/calculatorCW/actions/runs/49387550905/job/152002611370>,
    7f469175b79c446d72231250407b6c8f67180ec7 my failed CI run is saved
    in /evidence as failed_ci_run.png along with a local-before.txt file
    showing the failure to pass before implementing, and a
    local-after.txt file
-   CI diagnosis: The event that triggered the test fail was the lack of
    implementation within process_calculation, it ran using
    ubuntu-latest in the tests job. The Run the tests step failed
    through all of my batch_calculator tests due to the lack of
    implementation meaning none of the tests were producing the correct
    answer.
-   Cause and implementation fix: It was caused by a lack of code
    implementation in batch calculator as there was no code inside of
    process_calculation.I implemented the correct code for
    batch_calculator meaning my tests passed and the CI code allowed it
    to pass and merge.

## 3. Repeatable checks and local hook

-   Common check script: I use ./check.sh, which was created within
    labs, which runs all of my tests for calculator and batch_calculator
    and uses set -e to stop the script if the tests fail. I use this
    locally and in my Github actions.
-   Prerequisites and hook installation: I activated the virtual
    environment provided through source
    /opt/python-venv/sccm-4910/bin/activate. I used the lab machines and
    I changed the loal git hook using git config core.hooksPath hooks.
-   Blocked commit attempt: I changed one test in test_batch_calculator
    to have an incorrect answer. When I tried to commit, the pre-commit
    ran the quality gate which showed a failed test and didn't allow me
    to commit. The evidence is saved as failed_hook.txt in my evidence
    folder.
-   Permitted commit after the fix: I corrected my tests and then ran
    ./check.sh and all tests passed. I then committed and it the
    pre-commit hook allowed me. The demonstration commit code was
    cb4770d. Its terminal output is saved in evidence as
    pre-commit-passed.txt. This demonstration was done on a separate
    branch temporary branch which was deleted afterwards.
-   Hook limitations and independent CI checks: Pre-commit gives early
    feedback to prevent committing incorrectly to your local repository.
    However, hooks can be bypassed and therefore can by ignored and
    pushed through, so it is important to have tests within GitHub
    actions as well to prevent errors being pushed to main

## 4. Native and container batch runs

-   Native normal/mixed runs: I used commands python3 batch_runner.py
    data/mixed.csv mixed-results.csv and python3 batch_runner.py
    data/normal.csv results.csv. Evidence screenshots of both runs in
    evidence/ and had correct output when compared to expected results.
    Within the mixed batch it had one of the errors as INVALID_NUMBER,
    this was because there was a letter where it should've been a
    number. This was caught by my test_invalid_number() in
    test_batch_calculator.
-   Container build/run commands and image tag: I used a container image
    which was built with docker build -t calculator-batch:1.0 .. The
    image tag was calculator-batch: 1.0 as well
-   Input/output transfer: I used volume mounts to allow the container
    to access the provided input CSV files and then save my output files
    to a seperate folder, docker-result. This allowed me to access the
    files outside of the container.
-   Mixed-run interpretation: The mixed input contained both valid and
    invalid input. The errors I received were: 2. DIVISION_BY_ZERO, 4.
    UNKNOWN_OPERATOR, 5. INVALID_NUMBER, 8. INVALID_NUMBER. When
    compared to the expected result file these were all the correct
    errors to receive and were caused in the exact same way. My results
    files are stored under /evidence as mixed-result.csv and normal-
    result.csv.

<!-- -->

-   Python version and Docker environment: I used Python 3.12.3 as
    provided by the lab computers and created my container with
    python:3.12.3-slim. The university environment uses podman 4.9.3
    which is Docker compatible and allowed me to use Docker commands to
    build and run my smoke-check. Within GitHub actions, I used Docker
    for CI container building and smoke tests.

## 5. Container checks in CI during development

-   Checked-out source commit and CI run:
    b70fb259e8f0939006072d3722adfdd4578e9588,
    <https://github.com/charlottelang123/calculatorCW/actions/runs/50072936650/job/154372958680>
    I have a saved passed test within /evidence saved as
    passed_smoke_check.png
-   Test gate, image build and smoke-test outcomes: The python tests
    passed, the calculator image was built successfully and the smoke
    test was also completed without error. Evidence is saved as
    passed_smoke_check.png in /evidence.
-   Smoke fixture and expected-output check: The smoke check used
    ci/smoke_input.csv as its input and compared the containers output
    against expected_output.csv. The script ci/smoke_check.sh ran the
    container and used diff to compare the two. It tested addition,
    subtract, multiplication and division.
-   Failure handling: The check.sh and smoke_check.sh uses set -e which
    means when a command fails the script stops. So whenever a test
    fails, it stops the workflow and returns a non zero exit status.
    Causing the smoke test and the CI job to fail.

## 6. Reproduction notes

-   Checkout tested during development: final commit used for checkout:
    4113c4f, I created a fresh checkout using git clone –no-hardlinks to
    create a temporary repository. I ran through my whole README and got
    the correct results.
-   Documented setup and commands tried: I ran every command inside my
    README.md in order and was presented the correct answer everytime.
    You can see this evidence inside evidence/fresh_checkout_results.txt
-   Outcome and any limitations: The fresh checkout passed all the 15
    tests. The container image also completed successfully after I built
    the calculator:ci image. The docker command uses the Podman 4.9.3
    compatibility interface. The fresh-checkout commands and results are
    saved in evidence/fresh_checkout_results.txt

The final fresh checkout must test the declared release commit. Record
its outcome in `SUBMISSION.txt` after the documentation is committed, CI
passes and the final commit is tagged. Do not create another commit just
to insert that commit's own hash or CI-run URL into this file.
