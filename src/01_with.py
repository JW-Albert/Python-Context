import os

with change_dir("/tmp") as old_dir:
    print(f"old dir {old_dir}")
    print(f"current dir {os.getcwd()}")