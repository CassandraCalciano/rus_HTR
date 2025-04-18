import os
import requests
import zipfile
from pathlib import Path
from tqdm import tqdm

def download_file(url, destination):
    """Download a file from URL to destination with detailed progress bar."""
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    # Get the total file size
    total_size = int(response.headers.get('content-length', 0))
    block_size = 1024  # 1 Kibibyte
    
    print("Starting download...")
    with open(destination, 'wb') as file, tqdm(
        desc="Downloading materials",
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024
    ) as bar:
        for data in response.iter_content(block_size):
            if data:
                size = file.write(data)
                bar.update(size)
    
    print("Download completed.")

def prepare_data():
    """Download and prepare the dataset."""
    # Create data directory if it doesn't exist
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    
    # Download dataset
    dataset_url = "https://dl.dropboxusercontent.com/scl/fi/tv4tw0oek125whp5u84dr/materials1.zip?rlkey=j840cqfqjzkt05qnqi1cmmudi&dl=1"
    zip_path = data_dir / "materials1.zip"
    
    download_file(dataset_url, zip_path)
    
    # Extract dataset
    print("Unzipping files...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(data_dir)
    print("Files unzipped.")
    
    # Remove zip file
    print("Cleaning up downloaded zip file...")
    zip_path.unlink()
    print("Cleanup completed.")

if __name__ == "__main__":
    prepare_data() 