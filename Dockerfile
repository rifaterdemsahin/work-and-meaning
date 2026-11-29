FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY player.html review.html script.html index.html README.md MASTER_SPEC.md SPEC.md FINAL_SCRIPT.md FEEDBACK.md scenes.json versions.json cost.html cost.json claims.html claims.json pipeline.html /usr/share/nginx/html/
COPY scripts/vo.json /usr/share/nginx/html/scripts/
COPY assets/vo-*.wav assets/me.jpg "assets/rifat erdem sahin.jpeg" assets/vo.durations.json /usr/share/nginx/html/assets/
COPY transcripts/wc6-X5Z4hpk.txt transcripts/wc6-X5Z4hpk.srt /usr/share/nginx/html/transcripts/
COPY renders/ /usr/share/nginx/html/renders/
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]
