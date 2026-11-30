# 게임 안내 음성(MP3) 생성 스크립트 — edge-tts(Microsoft 신경망 음성, API 키 불필요)
# 사용: pip install edge-tts  →  python make_audio.py
# 문장을 고칠 때는 index.html의 TEXT에 있는 같은 문장도 함께 고쳐 주세요(브라우저 음성 대체용).
import asyncio, os
import edge_tts

VOICE = "ko-KR-SunHiNeural"
RATE = "-12%"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio")

LINES = {
    "intro": "과자를 지켜라! 공기를 뺀 과자 봉지가 있어요. 두꺼운 책을 눌러서 떨어뜨려 보세요.",
    "crash": "와장창! 공기를 뺀 봉지 속 과자가 모두 부서졌어요.",
    "ask": "과자를 지키려면 봉지에 무엇을 넣으면 좋을까요?",
    "ask_no": "물을 넣으면 과자가 눅눅해져요. 다시 생각해 볼까요?",
    "ask_ok": "맞아요! 새 과자 봉지에 공기를 넣어 볼까요? 펌프를 눌러 보세요.",
    "pump_more": "봉지가 부풀어 올라요! 조금만 더 눌러요.",
    "pumped": "과자 봉지가 빵빵해졌어요! 다시 책을 눌러서 떨어뜨려 보세요.",
    "safe": "통! 책이 튕겨 올랐어요. 공기가 들어 있는 봉지 속 과자는 부서지지 않았어요!",
    "q1": "공기를 뺀 과자 봉지에 책을 떨어뜨렸어요. 과자는 어떻게 되었나요?",
    "q2": "공기가 들어 있는 과자 봉지에 책을 떨어뜨렸어요. 과자는 어떻게 되었나요?",
    "q_ok": "딩동댕! 잘했어요!",
    "q_no": "다시 한번 생각해 볼까요?",
    "end": "참 잘했어요! 봉지 속 공기가 과자를 지켜 줘요. 그래서 과자 봉지에 공기를 넣어요.",
}

async def main():
    os.makedirs(OUT, exist_ok=True)
    for key, text in LINES.items():
        await edge_tts.Communicate(text, VOICE, rate=RATE).save(os.path.join(OUT, f"{key}.mp3"))
        print("saved", key)

asyncio.run(main())
