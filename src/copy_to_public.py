import os
import shutil

SRC = "static"
DST = "public"


def copy_to_public():
    cwd = os.getcwd()
    src_dir = os.path.join(cwd, SRC)
    dst_dir = os.path.join(cwd, DST)

    print(f"Removing the public directory at {dst_dir}")
    shutil.rmtree(dst_dir)
    print("Re-creating new public dir")
    os.mkdir(dst_dir)
    recursive_copy(src_dir, dst_dir)


def recursive_copy(src, dst):
    if os.path.isfile(src):
        print(f"copy from {src} to {dst}")
        shutil.copy(src, dst)
        return
    if not os.path.exists(dst):
        print(f"Creating dst directory at {dst}")
        os.mkdir(dst)
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)
        recursive_copy(src_path, dst_path)
