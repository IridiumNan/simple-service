# 安装注意事项

下载 iso 镜像推荐网址 <https://mirrors.tuna.tsinghua.edu.cn/ubuntu-releases/resolute/ubuntu-26.04.1-live-server-amd64.iso>

具体配置

- CPU: 2 核
- Memory(内存): 4G
- Disk(存储): 40G
- Network(网络): NAT 模式(保证可以上网)

在配置软件包的时候使用镜像源 `http://mirrors.tuna.tsinghua.edu.cn/ubuntu`

## APT 包管理器命令

```sh
# 更新 所有软件
sudo apt update && sudo apt upgrade -y

# 安装软件
sudo apt install xxx -y
```
