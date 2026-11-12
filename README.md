# aws-emulator-vs-localstack

Compares [AWS Emulator](https://github.com/aws/aws-emulator) and LocalStack 4.12 (last Community release that runs without an auth token) on GitHub-hosted `ubuntu-latest` runners.

Each job starts from a cold runner (no cache) and measures:

- `fetch`: package download (AWS Emulator `.deb`) or `docker pull` (LocalStack)
- `install`: `apt-get install` (AWS Emulator only)
- `start`: process/container start until the health endpoint answers
- First `CreateBucket` / `CreateTable` call
- p50 / p99 of 900 sequential S3 PutObject/GetObject and DynamoDB PutItem/GetItem calls (boto3)
- Resident memory after the benchmark

Run: Actions → bench → Run workflow.
