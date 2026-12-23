# Day6 多模态前置检查（纯标准库，已实测）：先确认图片文件真实类型/大小，再喂给模型
# 真调用看图模型时，把图片 base64 后按所用平台文档组装请求；各平台字段不同，不要照抄一家。
import base64, pathlib, sys

MAGIC = [(b"\x89PNG", "png"), (b"\xff\xd8\xff", "jpeg"), (b"GIF8", "gif")]

def check(path):
    data = pathlib.Path(path).read_bytes()
    kind = next((k for m, k in MAGIC if data.startswith(m)), "未知")
    return kind, len(data), base64.b64encode(data[:24]).decode()

if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else __file__
    kind, size, head = check(p)
    print(f"文件 {p}：类型={kind} 大小={size}字节 base64头={head}")
