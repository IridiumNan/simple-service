# Docker 安装和配置

- 安装 docker

```sh
sudo apt install docker.io docker-compose-v2 -y
```

- 写入镜像到配置文件 `/etc/docker/daemon.json`当中

```sh
sudo touch /etc/docker/daemon.json

# 编辑配置文件
sudo vim /etc/docker/daemon.json
```

```json
{
  "registry-mirrors": [
    "https://docker.m.daocloud.io",
    "https://docker.1ms.run"
  ]
}
```

- 重启服务

```sh
sudo systemctl daemon-reload
sudo systemctl restart docker
```

- 添加到 docker 组里面重新登录

```sh
sudo usermod -aG docker 你的用户名

exit
```

- 测试拉取image 并运行

```sh
docker run hello-world
```
