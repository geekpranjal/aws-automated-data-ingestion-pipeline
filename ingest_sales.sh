#!/bin/bash

BASE_DIR="$HOME/hcl-de-day3"

cd "$BASE_DIR" || exit 1

INCOMING="$BASE_DIR/incoming"
PROCESSED="$BASE_DIR/processed"
REJECTED="$BASE_DIR/rejected"
DUPLICATES="$BASE_DIR/duplicates"
CONFLICTS="$BASE_DIR/conflicts"
MANIFEST="$BASE_DIR/manifests/ingested_files.csv"
LOG_FILE="$BASE_DIR/logs/ingestion.log"

BUCKET="hcl-de-ingestion-pranjal-2026"
S3_PREFIX="raw/ingestion"

VALIDATOR="$BASE_DIR/validate_csv.py"
DUP_CHECKER="$BASE_DIR/check_duplicate.py"

log_message() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log_message "Starting ingestion process"

for FILE in "$INCOMING"/*.csv
do
    [ -e "$FILE" ] || continue

    FILENAME=$(basename "$FILE")

    log_message "Validating $FILENAME"

    if python3 "$VALIDATOR" "$FILE"; then

        log_message "$FILENAME passed validation"

        python3 "$DUP_CHECKER" "$FILE"
        CHECK_STATUS=$?

        if [ "$CHECK_STATUS" -eq 2 ]; then
            mv "$FILE" "$DUPLICATES/"
            log_message "DUPLICATE: $FILENAME moved to duplicates"

        elif [ "$CHECK_STATUS" -eq 3 ]; then
            mv "$FILE" "$CONFLICTS/"
            log_message "CONFLICT: $FILENAME moved to conflicts"

        elif [ "$CHECK_STATUS" -eq 0 ]; then

            if aws s3 cp "$FILE" \
                "s3://$BUCKET/$S3_PREFIX/$FILENAME"; then

                mv "$FILE" "$PROCESSED/"

                FILE_HASH=$(sha256sum "$PROCESSED/$FILENAME" | awk '{print $1}')
                TIMESTAMP=$(date -u '+%Y-%m-%dT%H:%M:%SZ')

                echo "$FILENAME,$FILE_HASH,UPLOADED,$TIMESTAMP" >> "$MANIFEST"

                log_message "$FILENAME uploaded and registered successfully"

            else
                log_message "ERROR: Upload failed for $FILENAME"
            fi

        else
            log_message "ERROR: Duplicate checker failed for $FILENAME"
        fi

    else
        mv "$FILE" "$REJECTED/"
        log_message "REJECTED: $FILENAME failed validation"
    fi
done

log_message "Ingestion process completed"
