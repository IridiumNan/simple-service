# apt 安装 openssh-server
sudo apt install openssh-server -y

# apt 安装nginx
sudo apt install nginx -y

# -

# 启动服务
sudo systemctl start nginx

# 开机自启动服务
sudo systemctl enable nginx

# 查看服务状态
sudo systemctl status nginx

# -

# 开启防火墙服务 (只需要执行一次就行了)
sudo ufw enable

# 查看防火墙状态
sudo ufw status

# 放行端口 22
sudo ufw allow 22

# 关闭端口 22
sudo ufw deny 22

# -

# ping
ping 192.168.122.10

# ncat 检查 192.168.122.10 的 22 号端口是否可以访问
ncat -w1 -vz 192.168.122.10 22
