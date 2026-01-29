import requests
import os

def download_file(url, filename):
    response = requests.get(url)
    response.raise_for_status()
    with open(filename, 'wb') as f:
        f.write(response.content)

def main():
    url = "https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/BBBP.csv"
    output_path = "download/BBBP.csv"
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"Downloading from {url} to {output_path}...")
    download_file(url, output_path)
    print("Download complete.")

if __name__ == "__main__":
    main()
