# aws-emulator-vs-localstack

Compares [AWS Emulator](https://github.com/aws/aws-emulator), LocalStack 4.12 (last Community release that runs without an auth token), [fakecloud](https://github.com/faiscadev/fakecloud) v0.51.0 and [Floci](https://github.com/floci-io/floci) 2.4.0 on GitHub-hosted `ubuntu-latest` runners.

Each job starts from a cold runner (no cache) and measures:

- `fetch`: package or binary download (AWS Emulator `.deb`, fakecloud tarball) or `docker pull` (LocalStack, Floci)
- `install`: `dpkg -i` (AWS Emulator only)
- `start`: process/container start until the health endpoint answers
- First `CreateBucket` / `CreateTable` call
- p50 / p99 of 900 sequential S3 PutObject/GetObject and DynamoDB PutItem/GetItem calls (boto3)
- Resident memory after the benchmark

Run: Actions → bench → Run workflow.

## Fidelity

`fidelity.yml` runs the fidelity tests from [aws/aws-emulator-evaluation-suite](https://github.com/aws/aws-emulator-evaluation-suite) for 12 services against each target. Non-AWS targets run with `--auth off` (fixed keys `test`/`test`).

Caveats:

- The suite is written alongside AWS Emulator, so gaps it finds are fixed there first. Scores favor AWS Emulator by construction.
- Tests in one job share one emulator; the suite recommends one emulator per test.
