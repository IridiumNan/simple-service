# Nginx 静态网页部署实战

## 核心步骤

- apt 安装 nginx

```sh
sudo apt install nginx -y
```

- 查看状态并启动

```sh
sudo systemctl status nginx

sudo systemctl start nginx
```

- 在服务端使用 127.0.0.1 进行访问测试

```sh
ping 127.0.0.1

# http 默认端口 80
ncat -w1 -vz 127.0.0.1 80

# curl 访问
curl http://127.0.0.1:80/
```

- 在客户端进行访问测试

将上面在本机进行测试的ip地址换成服务端ip即可

> [!NOTE]
> 这里从 ncat 步骤开始就会访问失败  
> 因为`ufw`还没有开放80端口

- 使用 `ufw` 开放端口

```sh
sudo ufw allow 80
```

- 客户端访问测试

重新访问

测试完成之后可以直接**打开浏览器**进行访问

- 下载自己的资源到 `/var/www/html` 当中

下载百度的首页

```sh
sudo curl https://www.baidu.com -o /var/www/html/baidu.html
```

下载提供的静态测试页面

```sh
# TODO:
```

- 客户端访问测试
- 修改资源之后访问

---
