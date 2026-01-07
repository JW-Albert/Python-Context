import os

class CtxManager:
    def __init__(self, old_path):
        self.old_path = old_path

    def __enter__(self):
        print("enter __enter__")
        return self.old_path

    def __exit__(self, *argc):
        os.chdir(self.old_path)

def change_dir(path):
    old_path = os.getcwd()
    os.chdir(path)

    return CtxManager(old_path)

tmp = change_dir("/tmp") # 進入上下文管理器
with tmp as old_dir:
    print(f"old dir {old_dir}")
    print(f"current dir {os.getcwd()}")
    # 執行完後，會自動執行 __exit__ 方法

print(f"After with dir is {os.getcwd()}")