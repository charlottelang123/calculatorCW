# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [e5a3cc808176a7f60da1334ab43bb004a701179d]
- Reused lab files, tests and examples: [imported batch_calculator, /data,
EVIDENCE.md, used previous lab work up to week 5 and batch_runner from 
student pack]
- Feature branch and PR: [My feature branch was called coursework, 
https://github.com/charlottelang123/calculatorCW/pull/3 
The image named PR_coursework.png within evidence shows that I have used this branch,
example_PR_changes.png shows the changes done within that PR and files_changed.png shows
the files added to and changed within this PR. In my PR I explain some of the
more vital changes but leaves out the adding of /data, as well as other student
pack imports and /evidence from the PR explanation. ]
- Self-review: [I reviewed any changes in my feature branch before merging 
a pull request.I checked the status and added any extra functionality needed 
from the student pack. I used git to manage my branch, coursework, and started with up
week 5 worth of calculator related lab work.]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R7, test_batch_calculator]
- Expected result and actual failure: [My expected result was for it to fail with an 
NotImplementedError before I completed batch_calculator and that was what I received]
- Before/fix commits: [before: b8e8f350a4e98f35eaaee4303bd469c14729e96a
fix: 9e6db8082bae5c35bf52f2b2842d6e0aca47a804]
- Failing/passing local runs: [I ran python3 -m pytest -v, before fixing it 
returned my normal calculator test as a pass but all of my batch calculator
tests as a fail and after implementing code, that flagged all of the errors 
required and if none were found then called the original calculator code, it
passed the tests.]
- Failing/passing CI runs: [Failing:
https://github.com/charlottelang123/calculatorCW/actions/runs/49381151051/job/151979856618
b8e8f350a4e98f35eaaee4303bd469c14729e96a
Passing:
https://github.com/charlottelang123/calculatorCW/actions/runs/49387550905/job/152002611370,
7f469175b79c446d72231250407b6c8f67180ec7 
my failed CI run is saved in /evidence as failed_ci_run.png along with a 
local-before.txt file showing the failure to pass before implementing, and a 
local-after.txt file]
- CI diagnosis: [The event that triggered the test fail was the lack of
implementation within process_calculation, it ran using ubuntu-latest in the 
tests job. The Run the tests step failed through all of my batch_calculator tests
due to the lack of implementation meaning none of the tests were producing the 
correct answer.]
- Cause and implementation fix: [It was caused by a lack of code implementation
in batch calculator as there was no code inside of process_calculation.I
implemented the correct code for batch_calculator meaning my tests passed and the
CI code allowed it to pass and merge.]


## 3. Repeatable checks and local hook

- Common check script: [I use ./check.sh, which was created within labs, which 
runs all of my tests for calculator and batch_calculator and uses set -e to stop
the script if the tests fail. I use this locally and in my Github actions.]
- Prerequisites and hook installation: [I activated the virtual environment 
provided through source /opt/python-venv/sccm-4910/bin/activate. I used the lab
machines and I changed the loal git hook using git config core.hooksPath hooks.]
- Blocked commit attempt: [I changed one test in test_batch_calculator to have
an incorrect answer. When I tried to commit, the pre-commit ran the quality gate
which showed a failed test and didn't allow me to commit. The evidence is saved 
as failed_hook.txt in my evidence folder.]
- Permitted commit after the fix: [I corrected my tests and then ran ./check.sh
and all tests passed. I then committed and it the pre-commit hook allowed me. The
demonstration commit code was cb4770d. Its terminal output is saved in evidence 
as pre-commit-passed.txt. This demonstration was done on a separate branch 
temporary branch which was deleted afterwards.]
- Hook limitations and independent CI checks: [Pre-commit gives early feedback
to prevent committing incorrectly to your local repository. However, hooks can be
bypassed and therefore can by ignored and pushed through, so it is important to
have tests within GitHub actions as well to prevent errors being pushed to main]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [used commands 
python3 batch_runner.py data/mixed.csv mixed-results.csv and
python3 batch_runner.py data/normal.csv results.csv, evidence screenshot of both
in evidence/ and had correct output when compared to expected results. Within
the mixed batch it had one of the errors as INVALID_NUMBER, this was because there was 
a letter where it should've been.]
- Container build/run commands and image tag: [I used a container image which
was built with docker build -t calculator-batch: 1.0. this was the image tag as
well]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
