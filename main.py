import sys
import xml.etree.ElementTree as ET

FPS = 25

file_name = sys.argv[1]

if len(sys.argv) > 2:
    THRESH = int(sys.argv[2])
else:
    THRESH = FPS

try:
    tree = ET.parse(str(file_name))
    root = tree.getroot()
except FileNotFoundError:
    print("Couldn't find the file")
    sys.exit(1)
    


def find_short_clips(root, THRESH):
    short_clips = []

    for clip in root.findall("./sequence/media/video/track/clipitem"):
        name = clip.find("name").text
        start = int(clip.find("start").text)
        end = int(clip.find("end").text)
        dur = end - start
        if  dur <= THRESH and start > 0 and end > 0:
            short_clips.append({
            "name": name,
            "start": start,
            "end": end,
            "duration": dur,
            })

    return short_clips


def report_short_clips(short_clips):
    for clip in short_clips:
        print(f"""Error found at frame {clip["start"]}
        Duration is {clip["duration"]} frames
        Name is {clip["name"]}""")


def main():
    flagged = find_short_clips(root, THRESH)
    report_short_clips(flagged)

if __name__ == "__main__":
    main()