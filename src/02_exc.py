import os

class CtxManager:
    def __init__(self, old_path):
        self.old_path = old_path

    def __enter__(self):
        print("enter __enter__")
        return self.old_path

    def __exit__(self, exc_type, exc_value, traceback):
        os.chdir(self.old_path)
        if exc_type is ZeroDivisionError:
            return True
        else:
            return False

def change_dir(path):
    old_path = os.getcwd()
    os.chdir(path)

    return CtxManager(old_path)

tmp = change_dir("/tmp") # 進入上下文管理器
with tmp as old_dir:
    print(f"old dir {old_dir}")
    1 / 0 # 故意產生錯誤
    print(f"current dir {os.getcwd()}") # -> 不會執行，因為 __exit__ 方法 return True 已經跳脫
    # 執行完後，會自動執行 __exit__ 方法

print(f"After with dir is {os.getcwd()}")