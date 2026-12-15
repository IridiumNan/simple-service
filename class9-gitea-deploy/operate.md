# Gitea Deploy

> [!NOTE]
> 这里使用的版本为 `28.4.0`

## 配置docker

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

## 启动容器

往 `docker-compose.yml` 当中写入

```yaml
networks:
  gitea:
    external: false

services:
  server:
    image: docker.gitea.com/gitea:28.4.0
    container_name: gitea
    environment:
      - USER_UID=1000
      - USER_GID=1000
    restart: always
    networks:
      - gitea
    volumes:
      - ./gitea:/data
      - /etc/timezone:/etc/timezone:ro
      - /etc/localtime:/etc/localtime:ro
    ports:
      - "3000:3000"
      - "222:22"
```

我们需要将倒数第二行的 `3000:3000` 修改为 `127.0.0.1:3000:3000` 保证本地监听的安全性

然后启动容器

```sh
docker compose up -d
```

## 网络配置

```sh
# 开放网页的访问端口
sudo ufw allow 3000 
```

## 客户端访问并创建用户

注意第一个登录访问的用户会获得配置的权限以及管理员的身份， 所以建议先

访问 `http://ip地址:3000/`

## 修改配置

修改最大上传文件限制

```sh
docker exec -it xxx /bin/sh

vi /data/gitea/conf/app.ini
```

找到 `[repository.upload]` 部分

添加 `FILE_MAX_SIZE=50000` (这里的单位是 MB)

找到 `[attachment]` 部分

添加 `MAX_SIZE=50000`

## 重启容器

```sh
exit

docker restart xxx
```

之后就可以正常使用gitea

gitea 的数据都存储在 `gitea/` 当中，迁移的时候只需要复制这个即可
