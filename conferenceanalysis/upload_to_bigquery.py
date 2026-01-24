import pandas as pd
from google.cloud import bigquery
import os

# Set your Google Cloud Project ID
PROJECT_ID = "gpu_dataset"
DATASET_ID = "techstack_conference"
TABLE_ID = "crm_leads"
CSV_FILE_PATH = "crm_import_ready.csv"

def upload_csv_to_bigquery(project_id, dataset_id, table_id, csv_filepath):
    client = bigquery.Client(project=project_id)
    table_ref = client.dataset(dataset_id).table(table_id)

    # Define the schema
    schema = [
        bigquery.SchemaField("Attendee_ID", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Full_Name", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("First_Name", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Last_Name", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Email", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Company", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Title", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Phone", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Address", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("City", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("State", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Postal_Code", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("County", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Events_Attended", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("Lead_Score", "INTEGER", mode="NULLABLE"),
    ]

    # Configure the job to load a CSV file
    job_config = bigquery.LoadJobConfig(
        schema=schema,
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,  # Skip the header row
        autodetect=False, # We are providing a schema
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE, # Overwrite table if it exists
    )

    # Make sure the dataset exists
    try:
        client.get_dataset(dataset_id)
        print(f"Dataset '{dataset_id}' already exists.")
    except Exception:
        print(f"Dataset '{dataset_id}' not found. Creating it now...")
        dataset = bigquery.Dataset(client.dataset(dataset_id))
        dataset.location = "US"  # Set the appropriate location for your dataset
        client.create_dataset(dataset, timeout=30)
        print(f"Dataset '{dataset_id}' created.")


    # Load the data from the CSV file
    with open(csv_filepath, "rb") as source_file:
        job = client.load_table_from_file(source_file, table_ref, job_config=job_config)

    job.result()  # Wait for the job to complete

    print(f"Loaded {job.output_rows} rows into {project_id}:{dataset_id}.{table_id}")

if __name__ == "__main__":
    # Ensure Google Cloud credentials are set up.
    # For local development, you might need to run:
    # gcloud auth application-default login

    # Check if the CSV file exists
    if not os.path.exists(CSV_FILE_PATH):
        print(f"Error: CSV file not found at {CSV_FILE_PATH}")
    else:
        upload_csv_to_bigquery(PROJECT_ID, DATASET_ID, TABLE_ID, CSV_FILE_PATH)
