import os
from moviepy import VideoFileClip, AudioFileClip, ImageClip, concatenate_videoclips, vfx, CompositeVideoClip
from PIL import Image, ImageDraw, ImageFont

def create_text_image(image_path, output_path, text):
    img = Image.open(image_path).convert("RGBA")
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 120)
    except:
        font = ImageFont.load_default()
        
    try:
        bbox = draw.textbbox((0,0), text, font=font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
    except AttributeError:
        text_w, text_h = draw.textsize(text, font=font)
        
    x = (img.width - text_w) // 2
    y = img.height - text_h - 100
    
    outline_color = "black"
    thickness = 4
    for dx in range(-thickness, thickness+1):
        for dy in range(-thickness, thickness+1):
            draw.text((x+dx, y+dy), text, font=font, fill=outline_color)
            
    draw.text((x, y), text, font=font, fill="white")
    img.convert("RGB").save(output_path)

def fit_to_1080p(clip):
    # Enforce standard 1920x1080 resolution
    w, h = clip.size
    if w / h > 1920 / 1080:
        # Wider than 16:9, fit to width 1920
        resized_clip = clip.resized(width=1920)
    else:
        # Taller than 16:9, fit to height 1080
        resized_clip = clip.resized(height=1080)
        
    return CompositeVideoClip([resized_clip.with_position("center")], size=(1920, 1080)).with_duration(clip.duration).with_audio(clip.audio)

def create_video():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    media_dir = os.path.dirname(script_dir)
    os.chdir(media_dir)

    print("Adding text to images...")
    create_text_image("jacks.jpeg", "jacks_with_text.jpeg", "Happy Birthday!")
    create_text_image("girija.jpeg", "girija_with_text.jpeg", "Happy Birthday!")

    print("Loading and resizing clips to 1080p...")
    clip1 = fit_to_1080p(VideoFileClip("preethi.mp4"))
    clip2 = fit_to_1080p(VideoFileClip("viji_venkat.mp4"))
    
    jacks_audio = AudioFileClip("jacks_audo.ogg")
    clip3_raw = ImageClip("jacks_with_text.jpeg").with_duration(jacks_audio.duration).with_audio(jacks_audio)
    clip3 = fit_to_1080p(clip3_raw)
    
    girija_audio = AudioFileClip("girija_audio.ogg")
    clip4_raw = ImageClip("girija_with_text.jpeg").with_duration(girija_audio.duration).with_audio(girija_audio)
    clip4 = fit_to_1080p(clip4_raw)
    
    clip5 = fit_to_1080p(VideoFileClip("sahana-shreyas-family.mp4"))

    # Transitions
    try:
        from moviepy.video.fx import FadeIn
        clip2 = clip2.with_effects([FadeIn(1.0)])
        clip3 = clip3.with_effects([FadeIn(1.0)])
        clip4 = clip4.with_effects([FadeIn(1.0)])
        clip5 = clip5.with_effects([FadeIn(1.0)])
        print("Applied FadeIn transitions.")
    except Exception as e:
        print(f"Could not apply transitions: {e}")

    clips = [clip1, clip2, clip3, clip4, clip5]
    
    print("Concatenating clips...")
    final_clip = concatenate_videoclips(clips)

    print("Writing final video Happy_Birthday_Dad.mp4...")
    final_clip.write_videofile("Happy_Birthday_Dad.mp4", fps=24, codec="libx264", audio_codec="aac", threads=4)
    print("Done!")

if __name__ == "__main__":
    create_video()
