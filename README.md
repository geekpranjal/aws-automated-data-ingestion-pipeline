# AWS Automated Data Ingestion Pipeline

An automated CSV data ingestion pipeline built using **Amazon EC2, Amazon S3, AWS CLI, IAM, Python, and Linux Shell Scripting**.

## Project Overview

This project automates the ingestion of CSV datasets from an EC2 instance into an Amazon S3 bucket. It validates incoming files, detects duplicate and conflicting datasets, and uploads valid files to S3.

## Architecture

```text
CSV Files
    |
    v
EC2 Instance (Amazon Linux)
    |
    v
Python Validation
    |
    v
Duplicate & Conflict Detection
    |
    v
Shell Script Orchestration
    |
    v
Amazon S3
(raw/ingestion/)
```

## Technologies Used

- Amazon EC2
- Amazon S3
- AWS IAM Roles and Policies
- AWS CLI
- Python
- Linux Shell Scripting
- Cron

## Key Features

- **CSV Validation:** Checks required columns, file naming, data types, and data consistency.
- **Duplicate Detection:** Uses SHA-256 hashing to identify previously processed files.
- **Conflict Detection:** Identifies files with the same name but different content.
- **Automated Ingestion:** Uploads valid CSV files to Amazon S3.
- **File Management:** Separates processed, rejected, duplicate, and conflicting files.
- **Logging:** Maintains execution logs for monitoring and troubleshooting.
- **Scheduled Execution:** Uses cron for periodic pipeline execution.
- **Failure Recovery:** Retains files when uploads fail so they can be retried.

## Project Structure

```text
aws-automated-data-ingestion-pipeline/
│
├── validate_csv.py
├── check_duplicate.py
├── ingest_sales.sh
├── run_ingestion.sh
├── incoming/
└── .gitignore
```

## AWS Configuration

- **Compute:** Amazon EC2
- **Storage:** Amazon S3
- **Region:** ap-southeast-2
- **S3 Destination:** `s3://hcl-de-ingestion-pranjal-2026/raw/ingestion/`
- **Authentication:** IAM Role attached to EC2

The EC2 instance uses an IAM role with restricted S3 permissions instead of storing AWS access keys on the instance.

## Execution

Run the ingestion pipeline from the project directory:

```bash
chmod +x ingest_sales.sh run_ingestion.sh
./run_ingestion.sh
```

Place CSV files in the `incoming/` directory for processing.

## Learning Outcomes

- Hands-on experience with AWS EC2 and S3.
- Understanding IAM roles and least-privilege permissions.
- Building automated ingestion workflows using Python and Shell Scripting.
- Implementing file validation and duplicate detection.
- Handling failures and maintaining execution logs.


## AWS Implementation Screenshots

### 1. Successful S3 Dataset Uploads

The following screenshot shows CSV datasets successfully uploaded to the Amazon S3 bucket under `raw/ingestion/`.

![Successful S3 uploads](docs/images/s3-successful-uploads.webp)

### 2. EC2 Instance

The EC2 instance used to execute the automated ingestion pipeline. The instance was stopped after completion of the lab to avoid unnecessary compute charges.

![EC2 instance stopped](docs/images/ec2-instance-stopped.webp)

## Author

**Pranjal Singh**

GitHub: [@geekpranjal](https://github.com/geekpranjal)