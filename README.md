---
editor_options: 
  markdown: 
    wrap: 72
---

## Calculator

A Python 3 calculator used from the Terminal, built step by step in
SCCM4910. This includes a command line calculator, a batch CSV
processor, automated test, a pre-commit hook and a container to test
said calculator.

## What it does

Add, subtract, multiply and divide two numbers; display the result.

Process inputs from CSV files and do the calculations required.

Produces CSV output files showing errors caught and correct answer to
valid inputs.

Handles errors: invalid numbers, division by zero, and incorrect
operations.

## Software

Python 3.12.3

Git

Docker-compatible command-line interface

Podman 4.9.3

## How to run it

### Set-up

To activate the virtual environment, run: source
/opt/python-venv/sccm-4910/bin/activate

Make sure to run commands from the root of the repository.

### Running the calculator

Run: python3 calculator.py

Enter the first number, operator (+ - \* /), then second number.

The program prints Result: followed by the answer. To quit press control
C.

### Running tests

To run quality gate, run: ./check.sh

This runs the given tests.

To check exit status, run: echo \$?

straight after.

All fifteen tests should come up with passed and exit status should be 0
for it to have succeeded.

### Running native batch calculations

To run the normal CSV file, run: python3 batch_runner.py data/normal.csv
results.csv

To run the mixed CSV file, run: python3 batch_runner.py data/mixed.csv
mixed-results.csv

The batch runner runs the inputs and should write the outputs and any
errors to the output CSV file (results.csv or mixed-results.csv)

### Installing the pre-commit hook

To enable the repositories pre-commit hook, run: git config
core.hooksPath hooks

The hook runs check.sh before a commit is accepted.

### Building a container image

To build the container image, run: docker build -t calculator-batch:1.0
.

### Running the container

You will need to create a file to put your docker results in, run: mkdir
-p docker-result

To run the normal batch, run: docker run --rm -v
"\$PWD/data:/app/data:ro" -v "\$PWD/docker-result:/app/output"
calculator-batch:1.0 data/normal.csv output/normal-results.csv

To run the mixed batch, run: docker run --rm -v
"\$PWD/data:/app/data:ro" -v "\$PWD/docker-result:/app/output"
calculator-batch:1.0 data/mixed.csv output/mixed-results.csv

The input is read-only within the container, the output is accessible
from outside the container in your file that was created.

### Running the CI smoke test

Run the new container image, which is used for github actions, run:
docker build -t calculator:ci .

After the previous container set-up steps, run: ./ci/smoke_check.sh

## Release notes

This project was developed to include:

-   A command line calculator

-   CSV batch processing

-   Automated unit testing

-   A reusable quality check script

-   A local pre-commit hook

-   A Docker file for batch calculator

-   GitHub Actions CI tests, image building and smoke tests.

## AI use

AI, specifically ChatGPT, was used for error checking when using git
commands I was unsure of and explanations for requirements within the
briefs. All code and evidence was written myself with only potentially
help within labs from TAs and professors.
