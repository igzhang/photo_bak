# photo_bak
## What is it
此项目配合immich项目，可以在满足基础的日常图片和视频备份的需求

## Why
- 3-2-1：存储3份、2种介质、1份异地
- 对大多数人来说，本地一份 + 云端一份即可
- 基于隐私保护需要，云端存储需要加密

## How to do
括号()内是需要手动执行的

```
上传文件--> (执行本项目)--> 查询到新上传文件--> 压缩加密 ->（手动上传到云盘）
```

## Usage
1. 暴露immich postgre的端口
2. 执行命令
```shell
## 环境变量
## DB_HOST
## DB_PORT
## DB_USER
## DB_PASSWORD
## DB_NAME
## COMPRESS_PASSWORD：压缩密码
## BAK_DIR：输出文件夹

# docker 
docker run -it --rm -v $(DIR):/data -e DB_PORT=$(DB_PORT) --net=host igzhang/photo_bak

# or makefile
make run DIR=${immich-app/library} DB_PORT=5433
```
3. 找到${immich-app/library}内的.bak文件，上传网盘

