FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY player.html review.html script.html comment.html thumbnail.html index.html README.md MASTER_SPEC.md SPEC.md FINAL_SCRIPT.md FEEDBACK.md scenes.json versions.json youtube.json cost.html cost.json claims.html claims.json pipeline.html /usr/share/nginx/html/
COPY scripts/vo.json /usr/share/nginx/html/scripts/
COPY assets/vo-*.wav assets/vo-*.words.json assets/me.jpg "assets/rifat erdem sahin.jpeg" assets/vo.durations.json assets/music.mp3 /usr/share/nginx/html/assets/
COPY assets/media/s01.mp4 assets/media/s09.mp4 assets/media/s16.mp4 assets/media/*.last.jpg assets/media/s*.png /usr/share/nginx/html/assets/media/
COPY captions/ /usr/share/nginx/html/captions/
COPY docs/ /usr/share/nginx/html/docs/
COPY transcripts/wc6-X5Z4hpk.txt transcripts/wc6-X5Z4hpk.srt /usr/share/nginx/html/transcripts/
COPY renders/ /usr/share/nginx/html/renders/
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]
