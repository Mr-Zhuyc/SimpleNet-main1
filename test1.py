import os
import shutil
from datetime import datetime

# ---------------------- 路径配置（需根据实际环境调整） ----------------------
# simplenet_mvtec文件夹的路径，示例为相对路径，可改为绝对路径（如"C:/xxx/results/MVTecADResults/simplenet_mvtec"）
simplenet_dir = os.path.join("D:/PythonProjects/SimpleNet-main/results/MVTecAD_Results/simplenet_mvtec")
run_dir = os.path.join(simplenet_dir, "run")

# ---------------------- 步骤1：创建带时间戳的新文件夹并复制内容 ----------------------
# 生成"年-月-日-时-分-秒"格式的单层文件夹名（如2026-01-06-20-15-30）
time_folder_name = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
# 拼接最终的新文件夹路径
new_folder = os.path.join(simplenet_dir, time_folder_name)

# 复制run文件夹的所有内容到新文件夹
shutil.copytree(run_dir, new_folder)

# ---------------------- 步骤2：删除run文件夹内的文件，保留文件夹结构 ----------------------
def clear_files_keep_folders(target_dir):
    for item in os.listdir(target_dir):
        item_path = os.path.join(target_dir, item)
        if os.path.isfile(item_path):
            # 是文件则直接删除
            os.remove(item_path)
        elif os.path.isdir(item_path):
            # 是文件夹则递归清理内部文件
            clear_files_keep_folders(item_path)

# 执行run文件夹的文件清理
clear_files_keep_folders(run_dir)