import subprocess

print("==========================================")
print("[*] 스마트홈 침입 탐지 시스템(IDS) 실시간 감시 시작!")
print("==========================================")

# '--tail', '0' 옵션을 추가하여 "과거 로그는 무시하고 지금부터" 감시합니다.
process = subprocess.Popen(['docker', 'logs', '-f', '--tail', '0', 'rtsp-server'], 
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

for line in process.stdout:
    log = line.strip().lower()
    
    # 신분증 위조 및 치고 빠지기(EOF) 모두 공격으로 간주!
    if any(key in log for key in ["unauthorized", "eof", "error", "fail", "closed: eof"]):
        print(f"\a🚨 [경고] 비정상적 접근(해킹/스캐닝) 시도 감지!!")
        print(f"   ㄴ 상세로그: {line.strip()}")
        
    # 정상 영상 연결 알림
    elif "reading from path" in log or "publishing" in log:
        print(f"👀 [알림] 정상 스트림 연결 유지 중")