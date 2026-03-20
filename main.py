from fastapi import FastAPI, UploadFile, File, HTTPException
from faster_whisper import WhisperModel
import io
import uvicorn

app = FastAPI()

# M1 Pro의 CPU 성능을 고려해 'base' 모델 사용 (필요시 'small'이나 'medium'으로 변경 가능)
# Docker 내부에서는 MPS(GPU) 접근이 복잡하므로 CPU 기반 최적화 모드(int8)를 사용합니다.
model = WhisperModel("base", device="cpu", compute_type="int8")

@app.get("/")
async def root():
    return {"message": "Whisper 로컬 API 서버가 작동 중입니다."}

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    # 1. 파일 확장자/타입 체크 완화
    # 브라우저 녹음 파일은 video/webm으로 인식될 때가 많습니다.
    if not (file.content_type.startswith("audio/") or file.content_type.startswith("video/")):
        raise HTTPException(status_code=400, detail=f"지원하지 않는 파일 형식입니다: {file.content_type}")

    try:
        audio_bytes = await file.read()
        audio_file = io.BytesIO(audio_bytes)

        # 2. ffmpeg가 설치되어 있다면 여기서 자동으로 변환되어 인식됩니다.
        segments, info = model.transcribe(audio_file, beam_size=5)
        
        transcription = "".join([segment.text for segment in segments])

        return {
            "text": transcription.strip(),
            "language": info.language,
            "language_probability": info.language_probability
        }
    except Exception as e:
        # 에러 메시지를 더 자세히 출력하여 원인을 파악합니다.
        print(f"Error detail: {e}")
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9090)