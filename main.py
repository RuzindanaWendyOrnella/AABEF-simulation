from idrobe_agent.agent import Agent
from idrobe_agent.idrobe_simulator import IDrobeSimulator
from idrobe_agent.utils import configure_logging
import json
import os


def main():
    configure_logging()
    env = IDrobeSimulator()
    # Try to find a local Kaggle archive in Downloads and ingest images
    downloads = os.path.expandvars(r"C:\Users\woor20\Downloads")
    archive_candidates = [
        os.path.join(downloads, "archive.zip"),
        os.path.join(downloads, "wardrobe-vision-dataset.zip"),
        os.path.join(downloads, "wardrobe-vision-dataset-1.zip"),
    ]
    found_archive = None
    for p in archive_candidates:
        if os.path.exists(p):
            found_archive = p
            break

    if found_archive:
        try:
            added = env.ingest_from_archive(found_archive)
            print(f"Ingested {added} items from archive at {found_archive}")
        except Exception as e:
            print("Failed to ingest archive:", e)
    else:
        # Try to load dataset metadata from Downloads if available
        metadata_path = os.path.join(downloads, "wardrobe-vision-dataset-metadata.json")
        if os.path.exists(metadata_path):
            try:
                with open(metadata_path, "r", encoding="utf-8") as f:
                    md = json.load(f)
                added = env.ingest_metadata(md)
                print(f"Ingested {added} items from metadata at {metadata_path}")
            except Exception as e:
                print("Failed to load metadata:", e)
        else:
            print("No archive or metadata file found in", downloads)

    agent = Agent(env)

    # Run the autonomous demo
    print("Starting IDrobe autonomous demo (5 steps)\n")
    agent.run(steps=5, delay=0.6)


if __name__ == "__main__":
    main()
