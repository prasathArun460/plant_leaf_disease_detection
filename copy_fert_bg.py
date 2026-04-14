import shutil

# Copy the fertilizer background image into static/images
src = "C:\\Users\\kpras\\.gemini\\antigravity\\brain\\bf4382b8-91bf-4724-aabf-4c26ca500f5f\\fertilizer_background_1774091773849.png"
dst = "c:\\Users\\kpras\\OneDrive\\Desktop\\plantHealth\\static\\images\\fertilizer_bg.png"
shutil.copy(src, dst)
print("Image copied successfully")
