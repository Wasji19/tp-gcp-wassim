from datetime import datetime

from google.api_core.exceptions import Conflict
from google.cloud import storage

PROJECT_ID = "memmiabdelmouez2026-14-40-50"  # projet du binôme
maintenant = datetime.now()
BUCKET_NAME = f"wassim-ci-{maintenant:%Y_%m_%d_%H_%M}"
LOCATION = "europe-west9"

client = storage.Client(project=PROJECT_ID)

try:
    new_bucket = client.create_bucket(BUCKET_NAME, location=LOCATION)
    print(f"Bucket créé : {new_bucket.name} dans {PROJECT_ID}")
except Conflict:
    print(f"Le nom de bucket '{BUCKET_NAME}' existe déjà.")
