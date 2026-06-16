import os
from moviepy import VideoFileClip, AudioFileClip, ImageClip, concatenate_videoclips, vfx
from PIL import Image, ImageDraw, ImageFont

def create_text_image(image_path, output_path, text):
    img = Image.open(image_path).convert("RGBA")
    draw = ImageDraw.Draw(img)
    try:
        # Try to load a large Arial font
        font = ImageFont.truetype("arial.ttf", 120)
    except:
        font = ImageFont.load_default()
        
    try:
        bbox = draw.textbbox((0,0), text, font=font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
    except AttributeError:
        # Fallback for older Pillow
        text_w, text_h = draw.textsize(text, font=font)
        
    x = (img.width - text_w) // 2
    y = img.height - text_h - 100
    
    # Draw outline
    outline_color = "black"
    thickness = 4
    for dx in range(-thickness, thickness+1):
        for dy in range(-thickness, thickness+1):
            draw.text((x+dx, y+dy), text, font=font, fill=outline_color)
            
    # Draw main text
    draw.text((x, y), text, font=font, fill="white")
    img.convert("RGB").save(output_path)

def create_video():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    print("Adding text to images...")
    create_text_image("jacks.jpeg", "jacks_with_text.jpeg", "Happy Birthday!")
    create_text_image("girija.jpeg", "girija_with_text.jpeg", "Happy Birthday!")

    print("Loading clips...")
    clip1 = VideoFileClip("preethi.mp4")
    clip2 = VideoFileClip("viji_venkat.mp4")
    
    jacks_audio = AudioFileClip("jacks_audo.ogg")
    clip3 = ImageClip("jacks_with_text.jpeg").with_duration(jacks_audio.duration).with_audio(jacks_audio)
    
    girija_audio = AudioFileClip("girija_audio.ogg")
    clip4 = ImageClip("girija_with_text.jpeg").with_duration(girija_audio.duration).with_audio(girija_audio)
    
    clip5 = VideoFileClip("sahana-shreyas-family.mp4")

    # Try applying fade-in transitions if available in moviepy 2.0
    try:
        from moviepy.video.fx import FadeIn, FadeOut
        clip2 = clip2.with_effects([FadeIn(1.0)])
        clip3 = clip3.with_effects([FadeIn(1.0)])
        clip4 = clip4.with_effects([FadeIn(1.0)])
        clip5 = clip5.with_effects([FadeIn(1.0)])
        print("Applied FadeIn transitions.")
    except Exception as e:
        print(f"Could not apply transitions: {e}")

    clips = [clip1, clip2, clip3, clip4, clip5]
    
    print("Concatenating clips...")
    # method="compose" automatically handles different clip sizes
    final_clip = concatenate_videoclips(clips, method="compose")

    print("Writing final video Happy_Birthday_Dad.mp4...")
    final_clip.write_videofile("Happy_Birthday_Dad.mp4", fps=24, codec="libx264", audio_codec="aac", threads=4)
    print("Done!")

if __name__ == "__main__":
    create_video()
