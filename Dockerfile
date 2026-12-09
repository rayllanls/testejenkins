# ⚠️ Dockerfile com más práticas de propósito (teste do Trivy misconfig)
FROM ubuntu:latest
ADD https://exemplo.com/instalador.sh /tmp/instalador.sh
RUN apt-get update && apt-get install -y curl python3 python3-pip
RUN chmod 777 /tmp/instalador.sh
ENV DB_PASSWORD=Xk9#mQ2vL8pR4tW7
COPY . /app
WORKDIR /app
RUN pip3 install -r python/requirements.txt
EXPOSE 22 5000
CMD python3 python/app.py
