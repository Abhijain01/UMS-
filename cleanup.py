import shutil
import os

try:
    if os.path.exists('backend'):
        shutil.rmtree('backend')
    if os.path.exists('frontend'):
        shutil.rmtree('frontend')
        
    with open('PROJECT_SUMMARY.md', 'r', encoding='utf-8') as src:
        content = src.read()
        
    with open('README.md', 'w', encoding='utf-8') as dst:
        dst.write(content)
        
    print("Cleanup and README update successful!")
except Exception as e:
    print(f"Error: {e}")
