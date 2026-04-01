import os
from scenedetect import detect, ContentDetector

def get_video_scenes(video_path, threshold=27.0):
    """
    Analyzes a video file and returns a list of scene start/end timestamps.
    Threshold 27.0 is a good default for modern movie trailers.
    """
    if not os.path.exists(video_path):
        print(f"Error: File {video_path} not found.")
        return []

    print(f"Analyzing: {os.path.basename(video_path)}...")
    
    # ContentDetector finds 'cuts' by comparing adjacent frames in HSV space
    scene_list = detect(video_path, ContentDetector(threshold=threshold))
    
    print(f"Found {len(scene_list)} scenes in {os.path.basename(video_path)}.")
    
    for i, scene in enumerate(scene_list):
        start, end = scene[0].get_timecode(), scene[1].get_timecode()
        print(f"  - Scene {i+1:02d}: {start} --> {end}")

    return scene_list

if __name__ == "__main__":
    # Test it on one of your downloaded trailers
    # Make sure the path matches your filename exactly!
    test_video = "data/inception.mp4" 
    scenes = get_video_scenes(test_video)