#converts videos to mp3
import os
import subprocess

# Define your folders
video_dir = 'video_folder'
audio_dir = 'audio_folder'

# Create audio folder if it doesn't exist
if not os.path.exists(audio_dir):
    os.makedirs(audio_dir)

files = os.listdir(video_dir)

for file in files:
    if file.endswith(".mp4"):
        print(f"Processing: {file}")
        
        try:
            # 1. Extract tutorial number and name
            # Splitting "1 - Max Consecutive Ones (Code).mp4"
            parts = file.replace(".mp4", "").split(" - ")
            tutorial_number = parts[0].strip()
            file_name = parts[1].strip()
            
            print(f"Tutorial No: {tutorial_number}, Name: {file_name}")

            # 2. Define Full Paths
            input_path = os.path.join(video_dir, file)
            output_filename = f"{tutorial_number}_{file_name}.mp3"
            output_path = os.path.join(audio_dir, output_filename)

            # 3. Correct FFmpeg Command
            # -vn: no video, -acodec libmp3lame: use mp3 encoder
            subprocess.run([
                'ffmpeg', 
                '-i', input_path, 
                '-vn', 
                '-acodec', 'libmp3lame', 
                output_path
            ])
            
        except IndexError:
            print(f"Skipping file (wrong format): {file}")