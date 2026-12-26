import os
import shutil
from PIL import Image

def batch_compress_images(folder_path, quality=80):
    """
    批量压缩文件夹内的图片
    
    :param folder_path: 目标文件夹路径
    :param quality: 压缩质量 (1-95)
    """
    # 1. 定义支持的图片后缀
    valid_extensions = ('.jpg', '.jpeg', '.png', '.webp', '.bmp')
    
    # 2. 在当前目录下创建 raw 文件夹
    raw_folder = os.path.join('./', 'raw')
    if not os.path.exists(raw_folder):
        os.makedirs(raw_folder)
        print(f"已创建 raw 备份文件夹: {raw_folder}")

    # 3. 遍历文件夹中的所有文件
    # 注意：os.listdir 只看当前层级，不会进入刚创建的 'raw' 子文件夹，天然避免了重复处理
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        # 跳过文件夹（比如刚创建的 raw 文件夹）
        if os.path.isdir(file_path):
            continue
            
        # 分离文件名和后缀
        name, ext = os.path.splitext(filename)
        
        # 4. 判断逻辑：是图片，且文件名里没有 "_compressed"
        if ext.lower() in valid_extensions and '_compressed' not in name:
            print(f"\n正在处理: {filename}")
            
            try:
                # 构造压缩后的新文件名和路径
                compressed_filename = f"{name}_compressed{ext}"
                compressed_path = os.path.join(folder_path, compressed_filename)
                
                # 打开并保存压缩图
                img = Image.open(file_path)
                
                # 如果是 PNG 且你想转成 JPG，可以取消下面两行的注释（JPG 体积通常更小）
                # if img.mode in ('RGBA', 'LA'): img = img.convert('RGB'); compressed_path = compressed_path.replace('.png', '.jpg')
                
                img.save(compressed_path, optimize=True, quality=quality)
                print(f"-> 成功生成压缩图: {compressed_filename}")
                
                # 5. 将原图移动到 raw 文件夹
                raw_path = os.path.join(raw_folder, filename)
                shutil.move(file_path, raw_path)
                print(f"-> 原图已成功移动到 raw/ 文件夹")
                
            except Exception as e:
                print(f"❌ 处理文件 {filename} 时发生错误: {e}")

    print("\n所有未标记图片处理完毕！")

# --- 使用示例 ---
if __name__ == "__main__":
    # 将下面的路径替换为你真实的文件夹路径（支持绝对路径或相对路径）
    TARGET_DIR = "./hu-bingwen.github.io/images" 
    
    # 执行批量压缩
    batch_compress_images(TARGET_DIR, quality=30)