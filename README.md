# Birthday Video Appa

Dei Sodiyattu, this repository contains the Python script used to automatically stitch together the videos and audio/image files for Appa's birthday video da sodiyattu!

## Prerequisites

If you are running this manually, you will need Python installed along with `moviepy` and `Pillow`. Just run this command da sodiyattu:
```bash
pip install moviepy Pillow
```

## Adding More Videos

To add more videos to the end of the birthday video, listen carefully da sodiyattu:

1. Place your new video files (e.g. `my_new_video.mp4`) in the same folder as the script.
2. Open `create_birthday_video.py` in a text editor.
3. Scroll down to where the clips are loaded and add your new clip using the `fit_to_1080p` function to ensure the resolution stays perfectly formatted. Type it exactly like this da sodiyattu:
   ```python
   clip6 = fit_to_1080p(VideoFileClip("my_new_video.mp4"))
   clip6 = clip6.with_effects([FadeIn(1.0)]) # Optional: add a fade-in transition
   ```
4. Update the `clips` list to include your new clip at the end:
   ```python
   clips = [clip1, clip2, clip3, clip4, clip5, clip6]
   ```

## Running the Script

### Using Gemini CLI
If you are using the **Gemini CLI**, you don't even need to write code! Simply run Gemini in this folder and tell it to do the work for you da sodiyattu:
> *"Hey Gemini, I've added a new video called `new_video.mp4` to this folder. Please update the `create_birthday_video.py` script to append it to the end of the video with a fade transition, and run the script to generate the final video!"*

### Running Manually
Simply execute the script in your terminal like this da sodiyattu:
```bash
python create_birthday_video.py
```
This will take a few minutes to process and will output the final `Happy_Birthday_Dad.mp4` video. Super simple da sodiyattu!
