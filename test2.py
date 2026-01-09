import os
import shutil
from datetime import datetime

# 执行result文件夹备份与删除操作（保留结果记录）
def backup_results_and_remove_original():
    # 自动获取SimpleNet-main主文件夹路径（因main.py位于此文件夹下）
    main_folder = os.path.dirname(os.path.abspath(__file__))
    # 原results文件夹的完整路径
    original_results_path = os.path.join(main_folder, "results")

    # 校验原results文件夹是否存在
    if not os.path.exists(original_results_path):
        print(f"⚠️  未检测到results文件夹，无需执行操作 -> 路径：{original_results_path}")
        return

    # 生成带时间戳的新文件夹名（格式：results年-月-日-时-分-秒）
    time_stamp = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
    new_folder_name = f"results{time_stamp}"
    new_folder_path = os.path.join(main_folder, new_folder_name)

    # 步骤1：复制results所有内容到新文件夹
    try:
        shutil.copytree(original_results_path, new_folder_path)
        print(f"✅  已将results内容复制到新文件夹：{new_folder_path}")
    except Exception as copy_err:
        print(f"❌  复制results失败：{str(copy_err)}")
        return

    # 步骤2：删除原results文件夹
    try:
        shutil.rmtree(original_results_path)
        print(f"✅  已成功删除原results文件夹：{original_results_path}")
    except Exception as del_err:
        print(f"❌  删除原results失败：{str(del_err)}")

# 执行备份与删除操作

backup_results_and_remove_original()