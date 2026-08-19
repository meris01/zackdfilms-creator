import os
import json
import subprocess
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

SCRATCH_DIR = r"C:\Users\meris\.gemini\antigravity\scratch\zackdfilms_analysis"
os.makedirs(SCRATCH_DIR, exist_ok=True)
VIDEOS_DIR = os.path.join(SCRATCH_DIR, "videos")
TRANSCRIPTS_DIR = os.path.join(SCRATCH_DIR, "transcripts")
os.makedirs(VIDEOS_DIR, exist_ok=True)
os.makedirs(TRANSCRIPTS_DIR, exist_ok=True)

def get_50_shorts():
    print("Fetching list of 50 latest shorts...")
    cmd = [
        "yt-dlp",
        "--flat-playlist",
        "-J",
        "https://www.youtube.com/@zackdfilms/shorts",
        "--playlist-end", "50"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        print("Error fetching playlist:", res.stderr)
        return []
    
    data = json.loads(res.stdout)
    entries = data.get("entries", [])
    print(f"Found {len(entries)} shorts.")
    return entries

def clean_vtt(vtt_path):
    if not os.path.exists(vtt_path):
        return ""
    with open(vtt_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    lines = content.splitlines()
    cleaned_lines = []
    prev_line = ""
    
    for line in lines:
        line = line.strip()
        if not line or line.startswith("WEBVTT") or "-->" in line or line.startswith("Kind:") or line.startswith("Language:") or line.startswith("NOTE"):
            continue
        # Remove tags like <c> </c> <00:00:01.000>
        clean = re.sub(r"<[^>]+>", "", line).strip()
        if clean and clean != prev_line:
            if prev_line and (clean.startswith(prev_line) or prev_line.endswith(clean)):
                if len(clean) > len(prev_line):
                    cleaned_lines[-1] = clean
                    prev_line = clean
            else:
                cleaned_lines.append(clean)
                prev_line = clean
                
    full_text = " ".join(cleaned_lines)
    words = full_text.split()
    dedup_words = []
    for w in words:
        if dedup_words and dedup_words[-1].lower() == w.lower():
            continue
        dedup_words.append(w)
    return " ".join(dedup_words)

def process_single_video(item_with_idx):
    idx, item = item_with_idx
    vid_id = item.get("id")
    title = item.get("title", "")
    url = item.get("url") or f"https://www.youtube.com/shorts/{vid_id}"
    
    vtt_file = os.path.join(TRANSCRIPTS_DIR, f"{vid_id}.en.vtt")
    info_json_file = os.path.join(TRANSCRIPTS_DIR, f"{vid_id}.info.json")
    
    # Download subtitles and json info
    cmd = [
        "yt-dlp",
        "--write-auto-subs",
        "--sub-lang", "en",
        "--skip-download",
        "--write-info-json",
        "--sub-format", "vtt/srt",
        "-o", os.path.join(TRANSCRIPTS_DIR, f"{vid_id}.%(ext)s"),
        url
    ]
    subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    transcript = clean_vtt(vtt_file)
    
    metadata = {}
    if os.path.exists(info_json_file):
        try:
            with open(info_json_file, "r", encoding="utf-8") as f:
                metadata = json.load(f)
        except Exception as e:
            pass
            
    video_record = {
        "index": idx,
        "id": vid_id,
        "title": title,
        "url": url,
        "duration": metadata.get("duration"),
        "view_count": metadata.get("view_count"),
        "like_count": metadata.get("like_count"),
        "description": metadata.get("description"),
        "tags": metadata.get("tags", []),
        "categories": metadata.get("categories", []),
        "upload_date": metadata.get("upload_date"),
        "transcript": transcript,
        "word_count": len(transcript.split()) if transcript else 0
    }
    
    txt_path = os.path.join(TRANSCRIPTS_DIR, f"{idx:02d}_{vid_id}.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(f"Index: {idx}\n")
        f.write(f"ID: {vid_id}\n")
        f.write(f"Title: {title}\n")
        f.write(f"URL: {url}\n")
        f.write(f"Duration: {video_record['duration']} seconds\n")
        f.write(f"Views: {video_record['view_count']}\n")
        f.write(f"Word Count: {video_record['word_count']}\n")
        f.write("-" * 50 + "\n")
        f.write(f"Transcript:\n{transcript}\n")
        
    print(f"[{idx}/50] Processed {vid_id} - '{title[:30]}' ({video_record['word_count']} words)")
    return video_record

def download_and_extract_all():
    entries = get_50_shorts()
    items_with_idx = [(i + 1, item) for i, item in enumerate(entries)]
    
    results = []
    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = {executor.submit(process_single_video, item): item for item in items_with_idx}
        for future in as_completed(futures):
            try:
                res = future.result()
                results.append(res)
            except Exception as e:
                print(f"Error processing video: {e}")
                
    # Sort results by index
    results.sort(key=lambda x: x["index"])
    
    master_file = os.path.join(SCRATCH_DIR, "all_50_shorts_data.json")
    with open(master_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
        
    # Also write a combined clean markdown file with all 50 transcripts
    combined_md = os.path.join(SCRATCH_DIR, "all_50_transcripts.md")
    with open(combined_md, "w", encoding="utf-8") as f:
        f.write("# 50 Latest Zack D. Films Shorts: Complete Transcripts & Metadata\n\n")
        for v in results:
            f.write(f"## {v['index']}. {v['title']}\n")
            f.write(f"- **Video ID**: `{v['id']}`\n")
            f.write(f"- **URL**: {v['url']}\n")
            f.write(f"- **Duration**: {v['duration']}s\n")
            f.write(f"- **Word Count**: {v['word_count']}\n")
            f.write(f"- **Views**: {v.get('view_count', 'N/A')}\n\n")
            f.write(f"### Transcript\n> {v['transcript']}\n\n")
            f.write("---\n\n")
            
    print(f"\nSuccessfully processed {len(results)} shorts.")
    print(f"Saved JSON to: {master_file}")
    print(f"Saved Markdown to: {combined_md}")

if __name__ == "__main__":
    download_and_extract_all()
