FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/danilatckachyov/SKV_labs"
WORKDIR /app
COPY numfile.py .
USER 65534:65534
ENTRYPOINT ["python", "/app/numfile.py"]
CMD ["-"]
