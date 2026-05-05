import whisper
import json
model = whisper.load_model("medium")
result = model.transcribe(audio = "audio_folder/output.mp3", 
                          language = "hindi" , 
                          task = "translate",
                          word_timestamps = False)

print(result["segments"])
chunks = []
for segment in result["segments"]:
    chunks.append({"start":segment["start"], "end" : segment ["end"], "text" : segment["text"]})
    print(chunks)
    with open("output.json" , "w") as f:
        json.dump(chunks, f )
