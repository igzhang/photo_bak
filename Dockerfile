FROM python:3.13-slim
WORKDIR /app
COPY dist ./dist
RUN sed -i 's@http://deb.debian.org@https://mirrors.tuna.tsinghua.edu.cn@g' /etc/apt/sources.list.d/debian.sources \
 && apt-get update \
 && apt-get install -y p7zip-full \
 && rm -rf /var/lib/apt/lists/*
RUN pip install dist/*.whl -i https://pypi.tuna.tsinghua.edu.cn/simple
CMD ["photo_bak"]