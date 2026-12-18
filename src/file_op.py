import os

pwd = os.getcwd()
data_dir = os.path.join(pwd, "data")

def write_file(file_path, content):
    # 追加写入
    with open(file_path, "a") as f:
        f.write(content)

def read_file(file_path, encoding="utf-8"):
    with open(file_path, encoding=encoding) as f:
        content = f.read()
    return content

def file_op():
    for file in os.listdir(data_dir):
        file_path = os.path.join(data_dir, file)
        content = read_file(file_path)
        print(content)
        write_file(file_path, "\nhello world")
        print(read_file(file_path))

if __name__ == "__main__":
    file_op()