# 1. 파이썬 3.10 기반의 가벼운 슬림 이미지 사용 (ARM64 지원)
FROM python:3.10-slim

# 2. 시스템 패키지 업데이트 및 ffmpeg 설치
# Whisper가 다양한 오디오 포맷(WebM 포함)을 처리하려면 ffmpeg가 반드시 필요합니다.
RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# 3. 컨테이너 내부 작업 디렉토리 설정
WORKDIR /app

# 4. 의존성 파일 복사 및 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. 소스 코드 복사
COPY main.py .

# 6. FastAPI 서버 포트 개방 (작성하신 코드의 9090 포트와 일치시킴)
EXPOSE 9090

# 7. 서버 실행
CMD ["python", "main.py"]