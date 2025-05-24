import os
import requests
from pathlib import Path

def download_pdf(url: str, filename: str) -> str:
    """Download a PDF from a URL and save it to the data directory."""
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    filepath = data_dir / filename
    
    # Download the file
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    with open(filepath, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
    
    return str(filepath)

def download_planning_docs():
    """Download both the MPS and LUB documents."""
    urls = {
        "mps": "https://cdn.halifax.ca/sites/default/files/documents/business/planning-development/regionalcentresmps-eff-25apr23-minorrev-2024-01198-toclinked.pdf",
        "lub": "https://cdn.halifax.ca/sites/default/files/documents/about-the-city/regional-community-planning/regionalcentrelub-eff-25april23-minorrev2024-01198-toclinked.pdf"
    }
    
    files = {}
    for doc_type, url in urls.items():
        filename = f"halifax_{doc_type}.pdf"
        try:
            filepath = download_pdf(url, filename)
            print(f"Successfully downloaded {doc_type.upper()} to {filepath}")
            files[doc_type] = filepath
        except Exception as e:
            print(f"Error downloading {doc_type.upper()}: {str(e)}")
    
    return files

if __name__ == "__main__":
    download_planning_docs() 