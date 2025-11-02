from metadata_extractor import process_all_images
import json

def main():
    folder_path = "image"  # Folder where images are stored
    metadata_list = process_all_images(folder_path)

    print("\n--- Extracted Metadata ---")
    print(json.dumps(metadata_list, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    main()
