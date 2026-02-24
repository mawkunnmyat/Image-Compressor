#!/usr/bin/env python3
"""
Image compressor: reduces file size while keeping resolution (Pillow).
Run: python3 image_compressor.py  (or 'python' after activating the venv)
"""
import os
from PIL import Image

def compress_image_pro(input_path, output_path):
    """
    Resolution မပြောင်းဘဲ Image ကို Professional ဆန်ဆန် Compress လုပ်ပေးမည့် Function
    """
    try:
        # Image ကို ဖွင့်ခြင်း
        with Image.open(input_path) as img:
            original_format = img.format
            
            # --- Best Practice 1: Metadata ဖယ်ထုတ်ခြင်း ---
            # EXIF data (GPS, Camera info) တွေက image size ကို ကြီးစေပါတယ်။ 
            # save လုပ်တဲ့အခါ metadata မပါအောင် လုပ်ပါမယ်။

            if original_format == 'PNG':
                # PNG အတွက် Lossless Compression Level (0-9)
                # Level 9 သည် အကောင်းဆုံး compress လုပ်သော်လည်း ပိုကြာတတ်သည်။
                img.save(
                    output_path, 
                    optimize=True, 
                    compress_level=9, 
                    format='PNG'
                )
                
            elif original_format == 'JPEG' or original_format == 'JPG':
                # --- Best Practice 2: Subsampling သတ်မှတ်ခြင်း ---
                # 'keep' သုံးခြင်းဖြင့် မူလ Resolution နှင့် Quality ကို မထိခိုက်စေပါ။
                # optimize=True က Huffman table ကို optimize လုပ်ပေးပါတယ်။
                img.save(
                    output_path, 
                    quality=85, # 85 သည် Human eye အတွက် lossless နှင့် အနီးစပ်ဆုံးဖြစ်သည်
                    optimize=True, 
                    subsampling=0, # 4:4:4 sampling (Lossless quality)
                    format='JPEG'
                )
                
            elif original_format == 'WEBP':
                # WebP သည် ခေတ်မှီ format ဖြစ်ပြီး lossless mode ပါဝင်သည်
                img.save(
                    output_path, 
                    lossless=True, 
                    quality=100, 
                    method=6 # စာရင်းဇယားတွက်ချက်မှု အကောင်းဆုံးလုပ်ရန် (0-6)
                )

        print(f"✅ Success: {output_path}")
        return True

    except Exception as e:
        print(f"❌ Error: {e}")
        return False

# အသုံးပြုပုံ
compress_image_pro("Resources_REDHuddlesPlaybook.png", "Resources_REDHuddlesPlaybook-compressed.png")