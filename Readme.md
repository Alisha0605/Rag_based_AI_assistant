__How to use this rag ai teaching assistant on  your own data__
#step 1 -> collect your videos
Move all your video files to the videos_folder


##step 2 -> convert to mp3
conert all video files to mp3 by running video_to_mp3

##step 3 -> convert mp3 to json
convert all mp3 files to json by running mp3_to_json

##step 4 ->  convert to json files to vectors 
use the file preprocess_json to convert the json files to a dataframe with  embeddings and save it as a joblib pickle 


##step 5 ->  prompt generation and feeeding to LLM.

Read the joblib file and load it into the memory,then create a relevant prompt as per the user query and feed it to the LLM.
