import os
from contextlib import contextmanager

@contextmanager
def change_dir(path):
    old_path = os.getcwd()
    os.chdir(path)
    try:
        yield old_path # -> 如同 __enter__ 方法，但 return 的是 yield 的值
    except ZeroDivisionError:
        pass
    os.chdir(old_path)

with change_dir("/tmp") as old_dir:
    print(f"old dir {old_dir}")
    1 / 0 # 故意產生錯誤
    print(f"current dir {os.getcwd()}") # -> 不會執行，因為 __exit__ 方法 return True 已經跳脫
    # 執行完後，會自動執行 __exit__ 方法

print(f"After with dir is {os.getcwd()}")