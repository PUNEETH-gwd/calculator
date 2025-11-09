import os
from mutagen.mp4 import MP4

def clean_video_metadata(folder):
    for fn in os.listdir(folder):
        if fn.lower().endswith('.mp4'):
            path = os.path.join(folder, fn)
            mp4 = MP4(path)

            # Inspect available tags (optional)
            # print(mp4.tags.keys())

            # Remove common metadata fields:
            for tag in ['\xa9ART', 'aART', '\xa9nam', '\xa9day', '\xa9cmt', '\xa9too']:
                if tag in mp4.tags:
                    mp4.tags[tag] = ""
            mp4.save()
            print(f"Cleaned metadata from: {fn}")

if __name__ == "__main__":
    folder = "/path/to/videos"
    clean_video_metadata(folder)
