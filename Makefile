docker:
	docker build -t igzhang/photo_bak:0.2 .

run:
	docker run -it --rm -v $(DIR):/data -e DB_PORT=$(DB_PORT) --net=host igzhang/photo_bak:0.2
