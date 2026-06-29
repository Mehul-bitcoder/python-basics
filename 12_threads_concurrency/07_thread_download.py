import threading
import requests
import time


def download_file(url):
    print(f"Starting download from {url}")
    response = requests.get(url)
    print(f"Finished download from {url} size: {len(response.content)} bytes")


urls = [
    "https://images.pexels.com/photos/34663573/pexels-photo-34663573.jpeg",
    "https://images.pexels.com/photos/32838840/pexels-photo-32838840.jpeg",
]

start = time.time()

threads = []

for url in urls:
    t = threading.Thread(target=download_file, args=(url,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.time()
print(f"All downloads completed in {end - start:.2f} seconds")
